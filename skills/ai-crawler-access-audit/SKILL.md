---
name: ai-crawler-access-audit
description: "Finds what stops AI crawlers and assistants from reading a site: robots.txt rules, Cloudflare and firewall blocks, rate limits, server errors and noindex or nosnippet tags, checked against what each bot actually received. Delivers a per-bot access map and an exact fix list. Use when someone asks whether ChatGPT, Claude, Perplexity or Google can read the site, why AI bots get 403s or errors, whether to block GPTBot or AI training, or how to set an AI crawler policy. Requires Slate (slatehq.com): Bot Analytics, the AI bot requests to your site from Cloudflare."
license: MIT
compatibility: "Needs Slate's Bot Analytics in the Slate app (connected to the site's Cloudflare) for what bots actually received. The robots.txt and page-tag checks work with any agent that can fetch URLs."
metadata:
  title: "AI crawler access audit"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Bot Analytics, Web research and Page audit in the Slate app; web_research, seo_page_audit (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-crawler-access-audit"
  author: "Slate"
  version: "1.0.0"
---

# AI crawler access audit

Shows, bot by bot, whether AI crawlers and assistants can read the site and what stops them: robots.txt rules, Cloudflare or firewall blocks, rate limits, server errors, and tags that keep pages out of AI answers. It starts from what the bots actually received (status codes, and whether Cloudflare or the site answered), not from what robots.txt says should happen, so it catches the edge-level blocks that a robots.txt check misses. The result is an access map per bot and a fix list with the exact lines and settings to change.

> **Requires Slate.** This skill runs on AI bot request data (status codes, Cloudflare blocks and errors per bot) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Bot Analytics isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Can ChatGPT read our site?", "are we blocking AI bots?", "why does GPTBot get 403s?", "should we block AI training?", "set our AI crawler policy", "Perplexity never cites us".
- After a CDN, firewall, hosting or bot-protection change, a migration or a redesign.
- Before AI visibility content work: a page a bot can't fetch can't be cited.
- Not for how much AI bots read and which pages: use `ai-bot-traffic-report`.
- Not for agent usability (llms.txt, markdown copies, MCP and API discovery): use `agent-ready-site-audit`.
- Not for Google crawl and index problems in general: use `technical-seo-audit` or `indexation-diagnosis`.

## What you need

Required:
- **Hostnames** that serve public content: apex, `www`, and subdomains such as `docs.`, `blog.`, `help.`. Each has its own robots.txt.
- **The policy** per bot role (search indexers, user-triggered fetchers, training crawlers). If unstated, assume "allow search and user-triggered bots" and ask about training: it's a business decision, so present the trade-off instead of choosing.

Optional:
- **Key pages**: default to the home page, pricing, the top 10 pages by traffic and any page AI engines cite.
- **Recent changes** to the CDN, firewall or hosting, with dates.
- **Who owns** robots.txt and Cloudflare, so each fix has an owner.

## Data and tools

- **In Slate:** Bot Analytics (connected to the site's Cloudflare) records every request from AI bots and search crawlers: per bot and company, the status codes they got, Cloudflare blocks, robots.txt and llms.txt fetches, and errors sorted into real pages, other URLs, and files or scanner probes, with who answered each error (Cloudflare or the site) and the trend by day. Requests that use a bot's name from the wrong addresses (spoofed) are already excluded. Check its health first: healthy, delayed, no data or disconnected; the 30 days imported before live counting began have daily totals only, no request detail. Web research reads robots.txt and pages; Page audit checks one URL's robots tags, status and canonical.
- **With the Slate MCP server:** Bot Analytics isn't available through MCP yet; do steps 3 and 4 in the app. `web_research` with `action: "scrape"` reads robots.txt and pages; `seo_page_audit` with `url` checks a page's meta robots, status and canonical.
- **Without Slate:** Cloudflare's own bot and AI crawler dashboards, or raw server logs filtered by user agent with IP verification. robots.txt and tag checks work with the agent's web fetch, and `curl -I` shows `X-Robots-Tag` headers. Without request data you can only say what the rules intend, not what bots received: label those findings "rules only".

## Procedure

1. **Write the policy down.** One line per role. Bot names, roles and what blocking each one means: `references/ai-crawlers.md`. Confirm the training decision with the user before step 6.
2. **Read robots.txt on every hostname.** Record the HTTP status first: 200 is rules; 4xx means no rules (all allowed); 5xx, a timeout or a challenge page served instead of the file tells compliant crawlers to stay away. For each bot in the reference list, find the group it uses (its own group if one names it, otherwise `*`), then the verdict for `/` and for each key page: allowed, blocked or partly blocked, with line numbers. Note lines your CDN adds (managed robots.txt, `Content-Signal`).
3. **Read what bots received.** In Bot Analytics, last 30 days (90 for low-traffic sites), per company and bot: requests, share of 2xx, 3xx, 4xx and 5xx, and Cloudflare blocks. Use the error view for real pages only; scanner probes (`/wp-login.php`, `/.env`) and missing images are noise. Flag:
   - any search or user-triggered bot with more than 5% of requests to real pages blocked or failing;
   - any bot the policy allows that has zero requests, or that fetches robots.txt and then stops;
   - any bot whose blocks or errors start on a specific date.
4. **Find who blocks.** Open each flagged path and check who answered:
   - Cloudflare 403 or challenge: a Cloudflare setting (AI crawler blocking, AI Crawl Control, Bot Fight Mode, a WAF custom rule, a country or network block).
   - Site 401 or 403: the app, a plugin or the origin firewall.
   - 429: a rate limit set too low for crawlers.
   - 5xx and timeouts: origin capacity; check whether they cluster at crawl peaks.
   - 404: links or old URLs bots still request. Redirect real pages that moved; ignore junk URLs.
   Match the start date to the change log from "What you need".
5. **Check tags on key pages.** Meta robots and `X-Robots-Tag`: `noindex`, `none`, `nosnippet`, `max-snippet:0`, `data-nosnippet` on main content, and canonicals that point elsewhere. These keep a page out of Google's AI Overviews and AI Mode even when crawling works.
6. **Classify every finding.** Intended block (matches the policy: leave it), unintended block (fix), error (fix), noise (ignore). Priority: P1 = a search or user-triggered bot blocked or failing on key pages; P2 = partial blocks, rate limits, 404s on moved pages; P3 = training-policy mismatches and tidy-ups.
7. **Write exact fixes.** robots.txt before and after, the Cloudflare setting and its new value, the redirect list. Allow good bots through verification (the CDN's verified-bot category or the vendor's published IP ranges), never by user-agent string: anyone can send "GPTBot".
8. **Set up the re-check.** Write down today's numbers per bot (requests, block rate, error rate). After the fix, re-fetch robots.txt at once; in Bot Analytics after 7–14 days, blocks and errors for the affected bots should fall and blocked pages should get their first visits.

## Output

```markdown
## AI crawler access: <site>, <date range>
Policy: search <allow/block> · user-triggered <allow/block> · training <allow/block> (confirmed by <name>)
Data: Bot Analytics (<health>), robots.txt fetched <date>

### Access map
| Bot | Role | robots.txt verdict (line) | Requests | Blocked % | Error % | Who blocks | Matches policy? |

### Findings (P1 first)
| # | Finding | Evidence (path, status, who answered, since) | Fix (exact) | Owner | Priority |

### robots.txt: proposed version
<full file, changes marked>

### Re-check on <date + 14 days>
Baseline per bot: <requests, blocked %, error %>
```

## Quality checks

- Every hostname's robots.txt was fetched and its HTTP status recorded.
- Every verdict cites a robots.txt line or a Bot Analytics number with its date range.
- Search, user-triggered and training bots are reported separately, never as "AI bots" in one line.
- Each error finding says who answered: Cloudflare or the site.
- Scanner and file noise is excluded from error rates.
- Bots with fewer than about 50 requests in the window are marked "too few requests to judge".
- The training-bot decision came from the user, not from you.

## Common mistakes

- **Checking only robots.txt.** Most accidental blocks now happen at the CDN or firewall. Look at what bots received.
- **Losing the `*` rules.** A `GPTBot` group with one `Disallow` line means GPTBot ignores everything under `User-agent: *`. Repeat the shared rules in each named group.
- **Blocking Google-Extended to stay out of AI Overviews.** It doesn't do that: AI Overviews use Googlebot and respect `nosnippet` and `noindex`.
- **One rule for all AI bots.** Blocking training does not require blocking search; blocking search to stop training costs visibility and saves nothing.
- **Faking user agents to test.** A request that says "ClaudeBot" from your laptop is unverified traffic; the real bot may be treated differently. Use the request data.
- **Rules for retired tokens.** Lines for `anthropic-ai` or `Claude-Web` do nothing today; check the current names.

## Related skills

- `ai-bot-traffic-report`: what AI bots read once they get in, and which pages they skip.
- `agent-ready-site-audit`: llms.txt, markdown copies, structured data and MCP or API discovery.
- `llms-txt-builder`: write the llms.txt that bots fetch.
- `technical-seo-audit`: crawl, index and rendering problems beyond AI bots.
- `aeo-geo-optimization`: the full AI visibility programme once access is fixed.
