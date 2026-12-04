---
name: multi-client-benchmark
description: "Compares AI visibility and organic search across an agency's client workspaces in one table: each client's mention rate, share of voice, rank and average position against its own tracked competitors, the change since the previous period, cited pages and answer sentiment, and organic authority, clicks and key events, normalised so clients of different sizes and prompt sets compare fairly. Names the leaders and laggards, checks what the leaders did that others could repeat, and reads each client's workspace separately so no client's data enters another's. Anonymised in anything shared outside the agency unless clients agreed. Use when someone asks to compare clients, a portfolio performance view, which clients are winning or losing in AI search, cross-client benchmarks, agency-wide results, or what's working across accounts. Requires Slate (slatehq.com): AI visibility and search data in each client workspace."
license: MIT
compatibility: "Requires Slate (app or MCP server) with one workspace per client. Through MCP it switches workspaces one at a time and reads the same metrics in each; client health and calls stay in the Slate app's Agency view. Without Slate, it needs a comparable AI visibility source per client, which usually doesn't exist."
metadata:
  title: "Multi-client benchmark"
  category: "Agency operations"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "list_workspaces, set_workspace, get_brand_context, list_topics_prompts, get_visibility_report, query_citations, query_sentiment, competitor_research, query_pages, create_artifact (Slate MCP); Agency, AI Tracker, Insights, Pages and site analytics, Semrush and Ahrefs, Sheets and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/multi-client-benchmark"
  author: "Slate"
  version: "1.0.0"
---

# Multi-client benchmark

Gives an agency one honest table of how its clients are doing in AI search and organic search, side by side: who is gaining, who is slipping, and what the gainers did that could work elsewhere. Comparing clients is easy to get wrong: a client tracked on 15 branded prompts will always look better than one tracked on 80 unbranded ones, and share of voice depends on how many competitors are tracked. This skill checks comparability before ranking, uses rates and changes rather than raw size, reads each client's workspace on its own, and keeps client names inside the agency.

> **Requires Slate.** This skill runs on AI visibility and search data in each client workspace from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Compare AI visibility across all our clients", "which clients are winning in AI search?", "portfolio results this quarter", "cross-client benchmark", "what's working across accounts?", "which clients are slipping?"
- Monthly or quarterly for the agency's leadership, before choosing which plays to roll out across clients, or to find accounts that need a strategy reset.
- Not for relationship risk, delivery and renewals: use `client-health-review`.
- Not for one client's report: use `client-monthly-report`.
- Not for one brand against its competitors in depth: use `ai-competitor-visibility-teardown`.

## What you need

Required:
- **Scope**: every client workspace the person can read (default), or a list; optionally a segment (service line, industry).

Ask for, or assume and state:
- **Period**: the last 30 days against the 30 before (default), or a quarter against the previous one.
- **Metrics**: AI visibility and organic search (default); add conversions if every client tracks comparable key events.
- **Audience**: internal (client names shown) or external, such as a case study, a sales deck or a public benchmark (anonymised, aggregated, and only with each client's agreement where any could be identified).

## Data and tools

- **In Slate:** Agency lists the clients and their workspaces, with services, so you know the set to compare (app only). Inside each client's workspace: AI Tracker and Insights for mentions, average position, share of voice by competitor and trend; AI Tracker for cited pages and answer sentiment; Pages and site analytics for Search Console and GA4 results on tracked pages; Semrush and Ahrefs for authority and estimated organic traffic. Keyword Tracker ranks and Search Console queries are app only. Keep the comparison table in the agency's own workspace (Sheets or Artifacts), never in a client's.
- **With the Slate MCP server:** `list_workspaces` for the set (leave out the agency's own, test and inactive workspaces). For each client, `set_workspace`, then: `get_brand_context` (domain, competitors); `list_topics_prompts` (`view: "prompts"`) to count active prompts; `get_visibility_report` with `view: "summary"` and the same `dateRange` (or `from` and `to`) for both periods, `brandInPrompt: ["UNBRANDED"]` and the same `platforms` for every client; `query_citations` (`view: "summary"`); `query_sentiment` (`view: "summary"`); `competitor_research` (`view: "overview"`, same `database`) for the client's domain; `query_pages` (`view: "list"`, `date_range`) for tracked pages. `set_workspace` changes the session's workspace: switch back to the agency's own workspace before saving with `create_artifact`. Client health and calls aren't available through MCP.
- **Without Slate:** a spreadsheet with one row per client, filled from each client's reports and Search Console and GA4 exports. Without a tracker that runs the same way for every client, leave the AI visibility columns out rather than mixing methods.

## Procedure

1. **Define the set.** List the client workspaces in scope. Name the ones left out and why: not readable, inactive, internal, or no tracking yet.
2. **Check comparability** for each client: number of active prompts, share that are unbranded, platforms tracked, number of competitors tracked, tracking start date. Rules: compare share of voice only between clients with at least 20 active unbranded prompts over the whole period on the same platforms; clients below that get "not comparable" for AI columns. A client whose tracking started inside the period has no change figure.
3. **Pull the same reads for every client.** Same period, same filters, same order. Log every failed read per client; missing is never zero.
4. **Normalise.** AI: mention rate (share of answers naming the client), share of voice, change in share of voice in percentage points, rank among the brands tracked, average position. Share of voice falls as more competitors are tracked, so show rank and mention rate beside it. Search: change in clicks and key events in percent, authority, and estimated traffic as a size band (small, medium, large) rather than a raw figure.
5. **Rank within segments.** By service line or industry where there are at least three clients in the segment; otherwise across the whole portfolio, saying so. Leaders and laggards per metric; a client leading on one metric only is noted, not crowned.
6. **Explain the leaders.** For the top three movers, find what changed: work shipped in the period (from the client's tasks), newly cited pages, a competitor's drop, a seasonal effect. A play becomes a "candidate to repeat" only when it shows up in at least two clients.
7. **Flag the laggards.** Two periods of decline, or a fall of more than five points of share of voice, gets a named next step: a strategy review, a prompt-set check, or a hand-off to `client-health-review` if results are hurting the relationship.
8. **Anonymise for external use.** Replace names with Client A, B, C; drop domains, competitor names and anything identifying; report medians and quartiles only when there are five or more clients; get consent before naming any client.
9. **Save** in the agency's own workspace. Never write a cross-client table, or any other client's numbers, into a client's workspace.

## Output

```markdown
## Client benchmark: <period> against <previous period>, <date>
Clients compared: <n> of <n> in scope. Not compared: <n> (<reasons>).
Filters: unbranded prompts, platforms <list>. Search figures: <provider>, <database>, pulled <date>.

| Client | Segment | Prompts | Mention rate | Share of voice | Change (pts) | Rank among tracked | Avg position | Own pages cited | Sentiment | Authority | Traffic band | Clicks change | Key events change |

### Portfolio medians (comparable clients only)
### Leaders, and what they did
### Laggards, and the next step
### Plays seen in two or more clients
### Not compared, and why
```

For an external version: the same table with Client A, B, C, no domains or competitor names, and medians and quartiles only.

## Quality checks

- Every client row was read from that client's own workspace, with the same period and filters.
- Comparability was checked; clients below the threshold are marked, not ranked.
- Changes are in points or percent; no ranking rests on absolute traffic.
- Failed reads are listed per client and never shown as zero.
- Each "play to repeat" is backed by two or more clients and dated work.
- The table was saved in the agency's own workspace only.
- Any external version is anonymised, aggregated and cleared with the clients it could identify.

## Common mistakes

- **Comparing different prompt sets.** Branded-heavy sets inflate visibility. Filter to unbranded prompts and check counts first.
- **Ranking by size.** A large brand's traffic says nothing about the agency's work. Rank on change and rates.
- **Share of voice without context.** Ten tracked competitors shrink everyone's share; show rank and mention rate beside it.
- **Copying a play from one client.** One success can be luck or seasonality; wait until it shows in two.
- **Leaking client data.** Writing a comparison into a client's workspace, or naming clients in a sales deck without consent, breaks trust and contracts.
- **Silent gaps.** A benchmark that quietly skips unreadable clients flatters the portfolio.

## Related skills

- `client-health-review`: relationship, delivery and renewal risk across the same clients.
- `client-monthly-report`: one client's results in detail.
- `ai-visibility-report`: deeper AI visibility analysis for one client.
- `ai-competitor-visibility-teardown`: one brand against its competitors in AI answers.
- `ai-prompt-set-builder`: fix a client's prompt set that isn't comparable.
