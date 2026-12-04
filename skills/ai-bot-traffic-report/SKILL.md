---
name: ai-bot-traffic-report
description: "Reports which AI crawlers and assistants visit a website and what they do there: visits by company, bot and purpose (answering people, AI search, training, agents), the pages they read, pages cited versus read but not cited versus never read, how fast new pages get found, and errors. Use when someone asks which AI bots visit the site, what ChatGPT or Claude reads, whether AI found a new page, for a monthly AI crawler report, or why some pages never get AI visits. Requires Slate (slatehq.com): Bot Analytics, the AI bot requests to your site from Cloudflare."
license: MIT
compatibility: "Needs Slate's Bot Analytics in the Slate app, connected to the site's Cloudflare. Not available through the Slate MCP server yet."
metadata:
  title: "AI bot traffic report"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Bot Analytics, AI Tracker and Dashboards in the Slate app; query_citations (Slate MCP) for cited pages"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-bot-traffic-report"
  author: "Slate"
  version: "1.0.0"
---

# AI bot traffic report

Turns a site's AI bot requests into a report a marketer can act on: which AI companies and bots came, how much of it was an assistant fetching a page to answer a person right then versus indexing or training, which pages they read, which of those pages AI answers cite, which important pages no AI bot has read, and how long new pages wait for their first AI visit. Bot requests are not people and not citations; the report keeps those apart and ends with the three to five actions the numbers support.

> **Requires Slate.** This skill runs on AI bot request data (visits by bot and purpose, pages read, first visits, errors) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Bot Analytics isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Which AI bots visit our site?", "what does ChatGPT read?", "did AI find our new page?", "monthly AI crawler report", "is Perplexity reading our docs?", "which pages does AI never read?"
- A monthly or quarterly check on AI discovery, or after publishing a batch of pages.
- Not for finding and fixing blocks and errors: use `ai-crawler-access-audit`.
- Not for people who click through from AI assistants: use `ai-referral-traffic-report`.
- Not for whether AI answers mention the brand: use `ai-visibility-report`.

## What you need

Required:
- **The site**, as connected in Bot Analytics. If several hostnames are connected, ask which ones count.
- **The period**: default the last 30 days against the 30 before.

Ask for, or assume and state:
- **Audience**: an executive summary (one screen) or the full report for the SEO or content team. Default: full report with a summary on top.
- **Folders that matter** (`/blog`, `/docs`, `/pricing`): default to the site's top-level folders.
- **Key pages** that should be read and cited: default to pricing, product pages and the top 20 pages by organic traffic.

## Data and tools

- **In Slate:** Bot Analytics, from the site's Cloudflare. Its overview shows AI visits over time, split by purpose, company or bot, with four measures: visits, visits from assistants answering people, pages read and errors. It also lists bots with their errors, one bot's trend and top pages, pages AI cites, pages read but not cited, pages never read, one page's history (visits by day and company, first visit per bot, citations), new pages with the time from publishing to the first AI visit, and errors. Filters: dates (up to about 13 months), hostname, purpose, company, bot, folder and status code. The raw request log covers the last 30 days and downloads as CSV; Dashboards can chart it. AI Tracker supplies the citations ("cited" means an AI answer to one of your tracked prompts linked the page).
- **With the Slate MCP server:** Bot Analytics isn't available through MCP yet; use the Slate app. `query_citations` with `view: "urls"` and `category: "OWNED"` lists your pages AI answers cite, for the cited-versus-read comparison.
- **Without Slate:** Cloudflare's own bot dashboards or the server's access logs. You then classify user agents into purposes yourself, verify bot IPs against the vendors' published ranges (spoofed bots are common), and you have no link to citations unless you track AI answers separately.

How Bot Analytics counts (use these words in the report):
- **AI visits** = requests from bots that answer people, build AI search indexes, collect training data or act as agents. Search engines and link previews are reported apart.
- **Answering people** = an assistant such as ChatGPT opened the page to answer someone's question right then. The closest thing in this data to live demand.
- **Page** = an HTML page, `.xml` or `.txt` file; a page's `.md` copy counts as the page. Scripts, images and scanner probes are not pages.
- **Imported days** = the 30 days before live counting began: daily totals only, no request detail.

## Procedure

1. **Check the data before the numbers.** Read Bot Analytics' health (healthy, delayed, no data, disconnected). If an import is still running, earlier days are incomplete: shorten the period or say so. Don't compare a period that includes imported days with one that doesn't on anything but daily totals.
2. **Headline.** Total AI visits for the period, split by purpose, and the change against the previous period. Lead with answering-people visits: they rise when assistants use the site to answer real questions.
3. **Companies and bots.** Rank companies (OpenAI, Anthropic, Google, Perplexity, Microsoft, Meta…) by AI visits, then the bots inside each. Note bots that appeared or vanished, and any bot whose error rate is above 5%.
4. **Pages AI reads.** Top 20 pages by answering-people visits and top 20 by AI search visits, with the folder split. Pages assistants fetch to answer people show what AI is using you for; compare that with what you want to be known for.
5. **Coverage against citations.** Sort key pages into four groups:
   - cited and read regularly: protect and keep current;
   - read but not cited: the bot gets the page but answers don't use it; hand to `aeo-page-optimizer`;
   - never read: a discovery problem (internal links, sitemap, llms.txt) or an access problem; check with `ai-crawler-access-audit`;
   - cited but rarely read: AI relies on an old copy; refresh the page if facts changed.
6. **New pages.** From the new-pages view: time to first visit per company for pages published in the period. Flag pages with no AI search visit after 14 days.
7. **Errors in one line each.** Error rate on real pages per company, the top three error paths and who answered (Cloudflare or the site). Anything above 2% on search or answering-people bots goes to `ai-crawler-access-audit`.
8. **Actions.** Three to five, each tied to a number in the report: which pages to link or add to the sitemap, which to rewrite for answers, which errors to fix, what to watch next month.

## Decision rules

- Report a change only when the slice has at least 100 requests in both periods and moved by 20% or more. Smaller moves are "flat".
- A bot or page with fewer than 50 requests in the period is "too few to judge"; don't rank it.
- Training crawls are not visibility. Never present a training-bot spike as a win.
- "Never read" needs at least 30 days of live data before it's a finding.

## Output

```markdown
## AI bot traffic: <site>, <start>–<end> vs <previous period>
Data: Bot Analytics (<health>), live data since <date>. Citations: AI Tracker, <n> tracked prompts.

### Summary (5 lines)
AI visits <n> (<change>); answering people <n> (<change>). Top company: <name>. <One coverage finding>. <One error finding>.

### By company and bot
| Company | Bot | Purpose | Visits | Change | Pages read | Error % |

### Pages AI uses
| Page | Answering-people visits | AI search visits | Cited? | Last read |

### Coverage of key pages
| Group | Pages | What to do |
(cited and read · read not cited · never read · cited, rarely read)

### New pages
| Page | Published | First AI visit (company) | Days |

### Errors
<one line per company; handoff if above threshold>

### Actions
1. <action>: <number it rests on>
```

## Quality checks

- Health and live-data start date are stated; imported days are not compared on request detail.
- Search engines and link previews are kept out of AI visit totals.
- Every change has both periods' numbers, and no percentage is given on fewer than 100 requests.
- "Cited" is described as citations in answers to tracked prompts, not all AI answers everywhere.
- Each action points to a specific page, folder or bot and the number behind it.
- No claim that bot visits are people or that reads cause citations.

## Common mistakes

- **Treating bot visits as audience.** A training crawler reading 10,000 pages is not 10,000 readers. Answering-people visits are the nearest proxy, and even those are fetches, not humans on the page.
- **Celebrating volume.** Total requests rise with crawl schedules. Report purpose and pages, not just the total.
- **Mixing in search engines.** Googlebot and Bingbot dwarf AI bots on most sites and hide the trend.
- **Calling a page ignored too early.** A bot may revisit only every few weeks. Wait 30 days of live data.
- **Reading "cited" too widely.** It covers answers to the prompts you track; untracked questions may cite the page too.
- **Explaining errors without checking who answered.** A Cloudflare block and a site 404 need different owners.

## Related skills

- `ai-crawler-access-audit`: fix the blocks and errors this report surfaces.
- `ai-referral-traffic-report`: the people who click through from AI answers.
- `aeo-page-optimizer`: rewrite pages that are read but not cited.
- `ai-visibility-report`: mentions, citations and share of voice in the answers themselves.
- `llms-txt-builder`: point bots at the pages you want read.
