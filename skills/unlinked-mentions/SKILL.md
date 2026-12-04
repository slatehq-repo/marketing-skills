---
name: unlinked-mentions
description: "Finds pages that already name your brand, products, founders or research without linking to you, checks each one is live, editorial and worth a link, picks the right page of yours to link to, and drafts a one-paragraph request per site. Use when someone asks for unlinked brand mentions, link reclamation from mentions, turning mentions into backlinks, who writes about us without linking, or easy link building wins."
license: MIT
compatibility: "Any AI agent with web search and web fetch. A mention monitor or a backlink tool's mentions report finds more, but isn't required."
metadata:
  title: "Unlinked mentions"
  category: "SEO: links and authority"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, query_citations, competitor_research, get_brand_context, import_csv_to_sheet, save_task (Slate MCP); Web research, AI Tracker and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/unlinked-mentions"
  author: "Slate"
  version: "1.0.0"
---

# Unlinked mentions

Finds the sites that already write about you but don't link, and turns the easiest of them into links. The writer has already decided you're relevant, so the ask is small: add a link to a sentence that's already there. The skill searches for every name people use for you (brand, products, founders, proprietary terms, study titles), filters out pages where a request would fail or backfire, chooses the most useful page of yours for each mention, and drafts a short, specific note. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to list your product names and spokespeople.

## When to use

- "Find unlinked mentions", "who mentions us without linking", "turn brand mentions into links", "link reclamation", "quick link building wins".
- After PR coverage, a launch, a data study or a conference talk, when new articles name you; and as a monthly sweep.
- Not for links you had and lost, or links to your dead pages: use `broken-link-fixer`.
- Not for getting into articles that don't mention you yet: use `link-gap-analysis` or `third-party-citation-outreach`.
- Not for monitoring coverage day to day: use `pr-monitoring`.

## What you need

Required:
- **Your domain** (and any other domains you own: docs, blog or regional sites, so links to them count as linked).
- **Names to search**: the brand and its common misspellings, product names, founders and spokespeople, proprietary terms or frameworks, titles of your studies and reports.

Ask for, or assume and state:
- **Window**: default the last 12 months. Older evergreen pages are worth asking too, with lower expectations.
- **Exclusions**: your own properties, social profiles, partner sites you'd rather approach another way.
- **Who sends**: the requests go from a real person at the company; ask who.

## Data and tools

- **In Slate:** Brand Kit holds the brand, product names, people and domains. Web research runs the searches and reads each page. AI Tracker shows which third-party pages AI engines cite for your tracked prompts, including pages that mention you; those are the most valuable to get linked. Semrush gives each mentioning site's authority and traffic.
- **With the Slate MCP server:** `get_brand_context` for names and domains; `web_research` with `action: "google_search"` for each search operator below, and `action: "scrape"` (`extract_mode: "markdown"`) on each result to confirm the mention and check its links; `query_citations` with `view: "urls"` and `category: "MENTIONED"` for cited pages tagged as mentioning you (confirm each by reading it); `competitor_research` with `view: "overview"` for a mentioning domain's authority and traffic; `import_csv_to_sheet` for the tracker; `save_task` for follow-ups.
- **Without Slate:** the agent's web search and web fetch do the core work. Ahrefs and Semrush have mention-tracking features, and free alerts (Google Alerts) catch new mentions as they appear.

## Procedure

1. **Build the name list** and the exclusion list (all your domains and subdomains, social profiles, review platforms you control). Confirm both in one message.
2. **Search.** For each name, run:
   - `"<name>" -site:<yourdomain>` (repeat the `-site:` for each domain you own)
   - `"<name>" -site:<yourdomain> intitle:<category word>` to focus on relevant articles
   - `"<study title>"` and `"according to <brand>"` for cited research
   - Search the same names in news results for recent coverage.
   Collect every result URL; stop when new searches return mostly repeats.
3. **Read each page and confirm.** Keep it only when:
   - The page is live and the mention is in the article body (not a comment, footer widget or tag page).
   - It means you, not another company with a similar name.
   - It has no link to any of your domains (check the whole page: the link may sit on another sentence, an image or a different page of yours). A nofollow link is still a link; leave it.
4. **Filter out bad asks.** Drop: forums and community threads (participate there instead), scraper and spam copies, syndicated press releases, negative or critical mentions (these need a response decision, not a link request), competitor-owned sites, and pages on sites with no organic traffic.
5. **Prioritise.** Score each kept mention 1–3 on:
   - **Site quality**: authority and traffic relative to the rest of the list.
   - **Relevance**: same topic and audience as you.
   - **Freshness**: published or updated in the last 12 months scores 3; older than three years scores 1.
   - **AI citation**: the page is cited by AI engines for your prompts scores 3.
   Work the highest totals first.
6. **Choose the link target.** The page that helps the reader most at that sentence: a product page when the product is named, the study when a statistic is quoted, the founder's bio or the homepage when a person or the company is named. Never default to the homepage when a better page exists.
7. **Find the person.** The author from the byline; else the editor or the site's content contact. Mark guessed addresses as unverified.
8. **Draft the request** (for the user to approve and send):
   - Thank them for the specific mention and quote the sentence.
   - Ask for one link, from that sentence, to the URL you chose, with one line on why it helps their reader.
   - Offer something only if it's genuinely useful (an updated figure, a higher-resolution chart).
   - Four sentences at most; one follow-up after 7–10 days.
9. **Track and recheck.** Log each request; 30 days after sending, read the page again and mark linked, declined or no reply. Rerun the sweep monthly or after any coverage spike.

## Output

```markdown
## Unlinked mentions: <brand>, <date>
Names searched: <list>. Window: <months>. Results reviewed: <n>; confirmed unlinked: <n>.

### Requests to send
| Page | Site (authority, traffic) | Sentence that mentions you | Your target URL | Contact (verified?) | Score |

### Drafts
**<site>**: Subject: <…>
<4-sentence draft>

### Not requested
| Page | Reason (forum, negative, scraper, no traffic, competitor) |

### Mentions that need a response, not a link
- <page>: <what it says>, suggested owner
```

## Quality checks

- Every listed mention was read on the live page today, and the missing link was checked across the whole page.
- Every mention refers to your company, not a namesake.
- Negative mentions are separated out, never sent a link request.
- Each request points to the most relevant page, not the homepage by default.
- Nothing is sent without the user's approval of the list and the wording.

## Common mistakes

- **Searching only the brand name.** Product names, founders and study titles often have more unlinked mentions than the brand.
- **Asking from a no-reply or generic address.** A named person gets answers; a template from "marketing@" doesn't.
- **Requesting a link on a critical article.** It reads as tone-deaf and can make the piece worse.
- **Homepage links for everything.** A quoted statistic should link to the study, a product mention to the product page.
- **Treating "no reply" as a loss.** Mentions on pages AI engines cite help your visibility even without a link; log them.
- **One-off sweeps.** New mentions appear every month after launches and coverage; make it a routine.

## Related skills

- `broken-link-fixer`: links you lost, and links that point to your dead pages.
- `offpage-authority`: where mention reclamation fits in the overall link plan.
- `pr-monitoring`: daily coverage of your brand and competitors.
- `third-party-citation-outreach`: get into the AI-cited pages that don't mention you yet.
- `entity-consistency-audit`: fix how your brand is described across the web.
