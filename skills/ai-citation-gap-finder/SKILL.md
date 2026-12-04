---
name: ai-citation-gap-finder
description: "Finds the domains and exact URLs that ChatGPT, Perplexity, Gemini and Google AI Overviews cite for your tracked prompts where your brand is absent, checks each page, classifies it (listicle, review site, directory, community thread, competitor page) and ranks it into a target list with a verdict per URL. Use when someone asks which sites AI engines trust in our category, where to get listed, why competitors get cited and we don't, citation gaps, AI citation sources, or a GEO off-page target list. Requires Slate (slatehq.com): AI Tracker citation data by domain, URL and category."
license: MIT
compatibility: "Requires AI Tracker citation data from Slate (app or MCP server): cited domains and URLs per prompt, and whether each cited page mentions the brand. A web fetch is used to verify pages. Nothing outside Slate gives the citation history."
metadata:
  title: "AI citation gap finder"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_citations, list_topics_prompts, query_prompt_analysis, get_brand_context, web_research, import_csv_to_sheet (Slate MCP); AI Tracker citations and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-citation-gap-finder"
  author: "Slate"
  version: "1.0.0"
---

# AI citation gap finder

AI answers lean on a small set of pages: listicles, review-site categories, directories, community threads, comparison articles. When those pages name your competitors and not you, the engines repeat them. This skill pulls every page cited for your tracked prompts, keeps the ones that don't mention you, proves the absence with a page read, and turns them into a ranked target list with one verdict per URL: pitch, get listed, earn reviews, join the thread, or publish a better page of your own.

> **Requires Slate.** This skill runs on AI Tracker citation data (the domains and exact URLs AI answers cite for your prompts, and whether each one mentions your brand) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Which sites do AI engines cite in our category", "where should we get listed", "why does ChatGPT cite them and not us", "citation gaps", "AI citation sources", "off-page targets for GEO".
- After an `ai-visibility-report` shows competitors winning through third-party pages.
- Not for planning the outreach to each page: use `third-party-citation-outreach` with this list.
- Not for one competitor's whole strategy: use `ai-competitor-visibility-teardown`.
- Not for Reddit threads in depth: use `reddit-aeo-playbook`.

## What you need

Required:
- **AI Tracker with citation data**: prompts with answers over the window. Brand and competitors come from Brand Kit.

Ask for, or assume and state:
- **Window**: default 90 days. Citations need volume; 30 days only for a large prompt set.
- **Scope**: all prompts, or a topic, a buying stage or unbranded prompts only. Default: unbranded prompts, Consideration and Purchase first.
- **Platforms**: all tracked, unless one engine matters most.
- **How many targets**: default the top 25 verified URLs.

## Data and tools

- **In Slate:** AI Tracker's citation views list cited domains and URLs with citation counts, change, platforms, average rank in the answer's sources, and a category: owned (your pages), competitor (their own sites), mentioned (a third-party page that names you), not mentioned (a third-party page that doesn't), social, other. Each URL opens to the answers that cited it. Sheets holds the target list.
- **With the Slate MCP server:**
  - `query_citations` with `view: "summary"` for the category mix; `view: "urls"` with `category: "NOT_MENTIONED"`, `limit: 100` and `offset` to page; `view: "domains"` for the roll-up; `view: "domain_urls"` with `domain` to drill into one site; `view: "responses"` with a `urlHash` for the answer excerpts that cited a URL, with each answer's prompt and the brands it named. Filter with `dateRange`, `platforms`, `topicId`, `buyingStage`, `questionType`, `brandInPrompt` or `promptIds`.
  - `query_prompt_analysis` (`view: "prompts"`) to know each prompt's stage; `get_brand_context` for brand and competitor names.
  - `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` to read each candidate page; `import_csv_to_sheet` to hand over the list.
- **Without Slate:** no citation history to start from. Running a few prompts by hand and noting their sources gives a small, one-day sample; label any list built that way as provisional.

## Procedure

1. **Set scope and window.** Confirm in one message if not given.
2. **Read the category mix.** Share of citations that are owned, competitor, mentioned, not mentioned and social, and the change. If not-mentioned and competitor pages carry most citations, off-page work matters more than owned pages for these prompts.
3. **Pull the candidates.** Not-mentioned URLs sorted by citations, then social URLs (Reddit, YouTube, LinkedIn) the same way. Keep competitor-owned URLs on a separate list: you can't get onto them, but you can out-write them.
4. **Normalise and filter.** Merge the same page under different URLs (www, trailing slash, tracking parameters). Keep URLs cited 3 or more times across 2 or more prompts or platforms in the window.
5. **See who the answers named.** For each remaining URL, read its answer excerpts: which prompts cited it, at what stage, and which brands those answers named. A page cited in answers that name three competitors and not you is a strong gap.
6. **Verify with a page read.** Ask each page: which companies or products does it name, in order; does it name <brand>; when was it last updated; is there a named author or editor; does it accept submissions, listings or reviews. A page that can't be read is "unverified", never an absence. A page that does name you moves to the "already there" list.
7. **Classify the page type**: editorial listicle, comparison or review article, review-site category page, directory or marketplace, community thread, video, news, documentation or standards body, Wikipedia.
8. **Score attainability, 0 to 4**, one point each: updated in the last 12 months; accepts submissions, listings or reviews; named author or editor with a contact route; open thread or comments. A page written by a competitor's employee scores 0.
9. **Give each URL a tier and a verdict** with the rules below.
10. **Write up** the list, the channel picture (which page types carry the gap), and the hand-offs.

## Decision rules

Tiers:
- **Tier 1**: cited 5+ times, on 2+ platforms, for Consideration or Purchase prompts, names 2+ competitors, attainability 2+.
- **Tier 2**: cited 3+ times, names 1+ competitor, attainability 1+.
- **Tier 3**: the rest that passed the filter. Watch them.

Verdicts:
- **Pitch inclusion**: listicle or comparison article, attainability 2+.
- **Get listed**: directory, marketplace or review-site category where you have no profile.
- **Earn reviews**: you're listed but below cited competitors on review count or rating.
- **Join the thread**: open community thread where a genuine, disclosed answer helps.
- **Publish a competing page**: attainability 0 or 1 but cited 5+ times, or a competitor-owned page; build a better owned page for the same question.
- **Ignore**: off-topic, abandoned, or cited only for prompts you don't care about.

## Output

A target list (table, CSV or sheet) and a one-page summary.

```markdown
## AI citation gaps: <brand>, <window>, <scope>
Citations analysed: <n> across <n> prompts and <platforms>. Category mix: owned <x%>, competitor <x%>, mentioned <x%>, not mentioned <x%>, social <x%>.

### Target list
| Tier | URL | Type | Citations | Platforms | Prompts (stage) | Competitors named | Names us? (read <date>) | Attainability | Verdict |

### Competitor-owned pages cited (out-write these)
| URL | Competitor | Citations | Prompts | Question it answers |

### Where the gap sits
<2–3 sentences: the page types carrying most gap citations, the platform where it's widest.>

### Already there / Unverified
<pages that name you; pages that couldn't be read>
```

## Quality checks

- Every "doesn't name us" claim rests on a dated page read; the rest are marked unverified.
- Every URL shows the prompts and stages it was cited for, not only a count.
- Competitor-owned pages are listed apart and never marked for outreach.
- Counts come from the tracker for a stated window and scope; nothing is estimated.
- The list names exact pages, not bare domains.

## Common mistakes

- **Domains instead of pages.** "g2.com" isn't a target; the cited category page is.
- **Trusting the category without reading.** Pages change; a page may have added you since, or the label may be wrong. Read it.
- **Chasing volume on Discovery prompts.** A page cited for "what is <category>" matters less than one cited for "best <category> for <persona>".
- **Pitching competitor-owned pages.** Out-write them instead.
- **Ignoring the reviews gap.** Being listed with five reviews next to competitors with five hundred is still a gap.

## Related skills

- `third-party-citation-outreach`: plan how to get onto each target page.
- `ai-competitor-visibility-teardown`: one competitor's cited pages and mentions in depth.
- `reddit-aeo-playbook`: the Reddit threads on this list.
- `review-generation-program`: when the verdict is "earn reviews".
- `directory-submissions`: when the verdict is "get listed".
- `ai-visibility-content-plan`: owned pages to build where the verdict is "publish a competing page".
