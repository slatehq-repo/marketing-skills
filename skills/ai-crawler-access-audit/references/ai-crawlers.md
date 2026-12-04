# AI crawlers, robots.txt and edge settings

Read this before step 1 of the audit. Vendors add and rename bots: before quoting a bot's purpose to a client, check the vendor's own bot page and note the date you checked.

## The three roles

| Role | What it does | Blocking it means | Default policy for a brand that wants AI visibility |
|---|---|---|---|
| Search indexer | Builds the index an assistant searches before answering | The assistant can't find or cite your pages | Allow |
| User-triggered fetcher | Opens a page because a person asked the assistant something right now | The assistant can't read the page for that person; some vendors say robots.txt may not apply to these | Allow |
| Training crawler | Collects text to train future models | Your content is left out of future training sets; current answers are not affected | Business decision: ask |

## Bots to check (user-agent token, vendor, role)

| Token | Vendor | Role | Notes |
|---|---|---|---|
| `OAI-SearchBot` | OpenAI | Search indexer | ChatGPT search |
| `ChatGPT-User` | OpenAI | User-triggered | OpenAI says robots.txt may not apply to user-initiated visits |
| `GPTBot` | OpenAI | Training | |
| `Claude-SearchBot` | Anthropic | Search indexer | |
| `Claude-User` | Anthropic | User-triggered | |
| `ClaudeBot` | Anthropic | Training | Older tokens `anthropic-ai` and `Claude-Web` are retired; old rules for them do nothing |
| `PerplexityBot` | Perplexity | Search indexer | |
| `Perplexity-User` | Perplexity | User-triggered | Perplexity says it generally ignores robots.txt |
| `Googlebot` | Google | Search indexer | Also feeds AI Overviews and AI Mode. Blocking it removes you from Google Search entirely |
| `Google-Extended` | Google | Training and Gemini grounding (a robots.txt token only) | Never appears in request logs. Does **not** control AI Overviews or AI Mode |
| `Bingbot` | Microsoft | Search indexer | Feeds Bing and Copilot |
| `Applebot` / `Applebot-Extended` | Apple | Search / training token | `Applebot-Extended` is a robots.txt token only |
| `meta-externalagent` / `meta-externalfetcher` | Meta | Training / user-triggered | |
| `Amazonbot` | Amazon | Search and assistant answers | |
| `DuckAssistBot` | DuckDuckGo | User-triggered answers | |
| `MistralAI-User` | Mistral | User-triggered | |
| `CCBot` | Common Crawl | Training (open dataset many labs use) | |
| `Bytespider` | ByteDance | Training | |

## How a crawler reads robots.txt

- It picks **one** group: the one whose `User-agent` matches its token most specifically. Only if no group names it does it use `User-agent: *`. A bot with its own group ignores everything in `*`.
- Groups that name the same token are merged.
- Inside the group, the rule with the longest matching path wins. On a tie, `Allow` wins.
- `Disallow:` with an empty value allows everything.
- File status: 200 = read the rules; 4xx = no rules, crawl everything; 5xx or a timeout = treat the whole site as blocked until the file comes back. A challenge page served instead of the file is a 403 or 503 HTML page, not rules: fix it.
- One file per hostname and protocol. `www.example.com/robots.txt` does not cover `docs.example.com`.

## Templates

Allow search and user-triggered bots, keep training open (no extra lines needed if `*` allows `/`):

```
User-agent: *
Disallow: /admin/
Disallow: /cart/

Sitemap: https://example.com/sitemap.xml
```

Allow search and user-triggered bots, block training crawlers:

```
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: CCBot
User-agent: Bytespider
User-agent: meta-externalagent
Disallow: /

User-agent: *
Disallow: /admin/
Disallow: /cart/

Sitemap: https://example.com/sitemap.xml
```

If a bot-specific group exists, repeat in it every `*` rule that should still apply to that bot.

## Tags that keep pages out of AI answers (even when crawling works)

- `noindex` (meta robots or `X-Robots-Tag` header): out of the index, so out of AI Overviews and AI Mode.
- `nosnippet`, `max-snippet:0`: Google won't quote the page in snippets or AI features. `data-nosnippet` on an element hides just that part.
- Bing reads `noarchive` and `nocache` to limit how page content is used in its chat answers.
- A canonical that points to another URL: the other URL is the one that gets indexed and cited.

## Edge and firewall settings that block AI bots (Cloudflare names; other CDNs have equivalents)

- The one-click setting that blocks AI crawlers, and AI Crawl Control (per-crawler allow or block). Newer Cloudflare zones may have AI crawlers blocked by default from setup.
- Bot Fight Mode and Super Bot Fight Mode: can challenge automated traffic, including bots you want.
- WAF custom rules that match user agents, countries or hosting-provider networks (AI bots run from cloud networks).
- Rate limiting rules: show up as 429s.
- "Under Attack" mode and JavaScript challenges: bots can't pass them.
- Managed robots.txt and Content-Signal lines (`search`, `ai-input`, `ai-train`): Cloudflare can add these to your robots.txt. Content-Signal is a Cloudflare proposal, not a standard; bots that don't support it ignore it.

Allow good bots by verification (the CDN's verified-bot category, or the vendor's published IP ranges), never by user-agent string alone: anyone can send `User-Agent: GPTBot`.
