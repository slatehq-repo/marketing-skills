---
name: ai-referral-traffic-report
description: "Reports the visits, signups and other conversions a site gets from ChatGPT, Perplexity, Gemini, Copilot, Claude and other AI assistants: sessions by assistant, landing pages, engagement, key events against the organic-search baseline, and trend, with the pages AI cites and reads beside them. Use when someone asks how much traffic AI sends, which pages ChatGPT sends people to, whether AI visitors convert, for an AI referral or AI traffic report, or to prove AEO impact. Requires Slate (slatehq.com): GA4 traffic and key events per page by channel and source, plus AI citation and AI bot data."
license: MIT
compatibility: "Needs GA4 traffic by channel and source per page, with key events. Built into Slate (app or MCP server); Bot Analytics (AI bot visits per page) is in the Slate app only. Google's AI Overviews and AI Mode clicks come from a Search Console export."
metadata:
  title: "AI referral traffic report"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, query_citations (Slate MCP); Pages and site analytics, AI Tracker and Bot Analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-referral-traffic-report"
  author: "Slate"
  version: "1.0.0"
---

# AI referral traffic report

Measures the people AI assistants send to the site: sessions from ChatGPT, Perplexity, Gemini, Copilot, Claude and others, the pages they land on, whether they engage, and whether they sign up or convert compared with organic search visitors. It puts the pages AI cites and the pages assistants fetch beside the visits, so the report shows where visibility turns into traffic and where it doesn't. Referral data undercounts AI influence (many people copy a name and search it later), so the report states that floor instead of hiding it.

> **Requires Slate.** This skill runs on GA4 traffic and key events per page by channel and source, AI citations and AI bot visits from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "How much traffic does AI send us?", "which pages does ChatGPT send people to?", "do AI visitors convert?", "AI referral report", "prove our AEO work is paying off".
- A monthly report, or before and after an AI visibility project.
- Not for whether AI answers mention you: use `ai-visibility-report`.
- Not for AI bots reading the site: use `ai-bot-traffic-report`.
- Not for multi-touch attribution across all channels: use `attribution-analysis`.

## What you need

Required:
- **GA4 connected** to Slate (or GA4 access), with the site's tracked pages.
- **The conversions that matter**: GA4 key event names (for example `sign_up`, `generate_lead`, `purchase`). If unknown, list the key events the data shows and ask which count.
- **Period**: default the last 90 days against the 90 before; AI referral numbers are small and monthly windows swing.

Optional:
- **Search Console's Generative AI performance export** (AI Overviews and AI Mode clicks and impressions by page). Ask for it; Slate doesn't split those out.
- **Self-reported attribution** ("How did you hear about us?" answers) or CRM source fields, if the signup form collects them.

## Data and tools

- **In Slate:** Pages and site analytics give GA4 sessions, users, engagement and key events per tracked page, scoped to a channel or a source/medium, and traffic by channel for the site. AI Tracker shows which of your pages AI answers cite, and for which prompts. Bot Analytics (app only) shows which pages assistants fetched to answer people, the leading signal for referral visits.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `filters.channel_group: ["AI Assistant"]` (GA4's default channel for recognised assistants), or `filters.source_medium` with exact GA4 values such as `"chatgpt.com / referral"`; add `date_range` (`preset` or `start`/`end`), `include.ai: true` for citation counts, and `sort.field: "key_events.<event_name>"`. With a channel or source filter, GA4 numbers and key events cover only that traffic, pages without it drop out, and Search Console numbers stay unfiltered. `query_pages` with `view: "timeseries"` and a `page_id` gives one page's daily series; `view: "citations"` its prompt-level citations. `query_citations` with `view: "urls"` and `category: "OWNED"` lists cited pages. Bot Analytics: not available through MCP yet; use the app.
- **Without Slate:** GA4 access or exports (Traffic acquisition by session source/medium and by landing page, with key events), plus the Search Console export. Without AI citation and bot data, you can report the traffic but not connect it to what AI says or reads.

## Procedure

1. **Check coverage.** Confirm GA4 is connected and synced through the end of the period, and which key events exist. Page-level traffic-source data covers tracked pages only; say how many pages are tracked.
2. **Define AI sources from observed data.** Use GA4's AI Assistant channel where the property has it. For dates before it existed, or assistants GA4 doesn't recognise, find the actual source/medium values (filter for `chatgpt`, `openai`, `perplexity`, `gemini`, `copilot`, `claude`, `deepseek`, `meta.ai`) and pass them exactly. ChatGPT also tags links with `utm_source=chatgpt.com`. Don't assume a list: record the values you found.
3. **Site level.** AI assistant sessions for the period, share of all sessions, previous-period change, weekly trend. Use the site-level channel report for totals; never add page rows up into users (one user visits several pages).
4. **By assistant.** Sessions, engagement rate and key events per assistant. Perplexity and ChatGPT usually lead; report what the data shows.
5. **Landing pages.** Top 20 tracked pages by AI assistant sessions, with key events per page. Mark each page cited or not cited by AI answers (AI Tracker citations).
6. **Conversion quality.** Key event rate (key events per 100 sessions) for AI assistant traffic against Organic Search on the same pages. Below 20 key events in a group, report counts, not rates.
7. **Where visibility doesn't turn into visits.** Compare three lists: pages AI cites, pages assistants fetch to answer people (Bot Analytics) and pages AI visitors land on. Cited and fetched but few visits: the answer satisfies people without a click, or the citation link is buried; check the answer text. Visits to pages you didn't expect: AI sends people there for a reason; read the prompts that cite them.
8. **Google's AI features.** If the Search Console export is available, add AI Overviews and AI Mode clicks by page. In GA4 those clicks sit inside Organic Search and can't be separated.
9. **State the floor and the actions.** Name what's missing (app traffic without a referrer lands in Direct; people who search the brand later land in organic or direct). Close with three to five actions tied to the numbers.

## Decision rules

- Report a change only when both periods have at least 50 AI assistant sessions for that slice.
- Treat an assistant with fewer than 30 sessions as "too small to compare".
- A key event rate needs 20 or more key events behind it; otherwise give the raw counts.
- Never attribute a rise in Direct or branded search to AI without evidence (self-reported answers, timing tied to a citation change); call it "possible AI influence, unproven".

## Output

```markdown
## AI referral traffic: <site>, <start>–<end> vs <previous>
Sources: GA4 via Slate (synced to <date>, <n> tracked pages); AI Tracker; Bot Analytics; Search Console export <yes/no>.
AI sources counted: <channel and exact source/medium values>.

### Summary
AI assistant sessions <n> (<share>% of all, <change>). Key events <n> (<rate> per 100 vs <rate> organic). Top assistant: <name>. Top landing page: <url>.

### By assistant
| Assistant | Sessions | Change | Engagement rate | Key events | Rate per 100 |

### Landing pages
| Page | AI sessions | Key events | Cited by AI? | Assistant fetches (30d) |

### Google AI Overviews and AI Mode (Search Console)
| Page | Clicks | Impressions | CTR |

### What this undercounts
<one paragraph>

### Actions
1. <action>: <number it rests on>
```

## Quality checks

- Every number names its source, the period and the sync date.
- The exact AI source values used are listed.
- Site totals come from the channel report, not from summed page rows.
- Rates have the counts behind them and respect the minimums above.
- Cited, fetched and visited are kept as three separate measures.
- The undercount is stated in plain words.

## Common mistakes

- **Counting only the AI Assistant channel for old periods.** Before GA4 recognised assistants, those visits sat in Referral. Use source/medium for older dates.
- **Expecting Google AI Overviews in GA4.** They count as Organic Search; only Search Console separates them.
- **Calling referrals "AI impact".** Most AI influence arrives later through brand search or direct visits. Referrals are the measurable floor.
- **Percent changes on tiny numbers.** "ChatGPT traffic up 300%" from 4 to 16 sessions misleads a leadership team.
- **Summing users across pages.** One person on three pages is one user, not three.
- **Ignoring landing pages you didn't plan for.** They show what AI actually recommends you for.

## Related skills

- `ai-visibility-report`: mentions, citations and share of voice in AI answers.
- `ai-bot-traffic-report`: which pages assistants and AI crawlers read.
- `attribution-analysis`: AI assistants within full multi-channel attribution.
- `tracking-plan`: set up key events and a "How did you hear about us?" field.
- `marketing-dashboard`: put these numbers on a recurring dashboard.
