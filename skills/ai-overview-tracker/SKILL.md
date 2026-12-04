---
name: ai-overview-tracker
description: "Finds which of your keywords trigger Google AI Overviews (and AI Mode), checks whether your pages are cited in them and who is cited instead, sets the triggering keywords up for weekly tracking, and sorts each keyword into defend, fix, gap or ignore. Use when someone asks which keywords show AI Overviews, whether Google's AI cites us, why clicks fell while rankings held, to track AI Overview citations, or to plan content for AI Overviews. Requires Slate (slatehq.com): live Google AI Overview and AI Mode answers with citations, keyword and ranking data, and AI Tracker."
license: MIT
compatibility: "Needs live Google AI Overview and AI Mode results with citations, keyword volume and ranking data, and repeated runs over time. Built into Slate (app or MCP server). Search Console's Generative AI performance export adds page-level AI Overview clicks."
metadata:
  title: "AI Overview tracker"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "web_research, keyword_research, competitor_research, manage_topics, bulk_prompts, get_visibility_report, query_citations, query_pages (Slate MCP); Live AI search, Semrush, Ahrefs and AI Tracker in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-overview-tracker"
  author: "Slate"
  version: "1.0.0"
---

# AI Overview tracker

Takes a keyword list, checks each keyword live in Google AI Overviews (and AI Mode) several times, and records whether an Overview appears, which pages it cites, and whether yours is one of them. Each keyword is then placed against your organic ranking, which tells you what to do: defend a citation you have, fix a page that ranks but isn't cited, fill a gap, or ignore. The keywords that trigger Overviews go into weekly tracking, so the next report shows movement instead of one snapshot of a feature that changes daily.

> **Requires Slate.** This skill runs on live Google AI Overview and AI Mode answers with their citations, keyword and ranking data, and AI Tracker from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Which of our keywords show AI Overviews?", "does Google's AI cite us?", "who gets cited instead of us?", "clicks dropped but rankings didn't", "track our AI Overview citations", "what should we write to get into AI Overviews?"
- Quarterly, or after a Google update, a content refresh or a drop in click-through rate.
- Not for visibility across ChatGPT, Perplexity, Claude and Gemini: use `ai-visibility-report`.
- Not for rewriting one page so it gets cited: use `aeo-page-optimizer`.
- Not for featured snippets in classic results: use `featured-snippet-optimizer`.

## What you need

Required:
- **Domain** and **country** (AI Overviews differ by country and language).
- **Keywords**: 30–200. If none are given, build them in step 1.

Optional:
- **Competitors** to watch in citations (default: the domains cited most in step 2).
- **Search Console's Generative AI performance export** for page-level AI Overview and AI Mode clicks and impressions. Slate doesn't split those out; ask for it.
- **Budget**: each live check uses credits. Default plan: 3 checks per keyword, so 150 keywords is 450 checks; confirm before you run.

## Data and tools

- **In Slate:** Live AI search returns the current Google AI Overview or AI Mode answer for a query, with its cited URLs. Semrush and Ahrefs give volume, question keywords and who ranks; Search Console data on the Pages screen gives clicks, impressions and CTR per page. AI Tracker runs the triggering keywords on a schedule with Google AI Overviews and AI Mode as platforms; Sheets or Workflows handle long lists.
- **With the Slate MCP server:** `web_research` with `action: "llm_search"`, `query` (the keyword as typed), `platforms: ["google_ai_overview", "google_ai_mode"]` and `country`. `keyword_research` with `view: "overview"` for volume, `view: "related"` and `keyword_type: "questions"` for question keywords, `view: "organic_results"` for who ranks; `competitor_research` with `view: "organic_keywords"` on your own domain for what you rank for. For tracking: `manage_topics` then `bulk_prompts` with `action: "upload"`, `platforms: ["GOOGLE_AI_OVERVIEW", "GOOGLE_AI_MODE"]`, `countries` and a weekly `cronExpr`; read results with `get_visibility_report` and `query_citations` filtered to those platforms. `query_pages` for clicks and CTR per page.
- **Without Slate:** you'd need a SERP API that returns AI Overview text and citations per keyword, run repeatedly, plus keyword and ranking data from Semrush or Ahrefs. Search Console's Generative AI performance report shows AI Overview clicks per page but not which keywords. Manual checks in a browser are personalised and don't scale.

## Procedure

1. **Build the keyword set.** Start from keywords you rank 1–20 for (they have traffic at stake), add target keywords from the content plan and question keywords from your top topics. Keep informational, comparison and "how to" searches; drop navigational brand searches, which rarely show Overviews. Record volume and your current position.
2. **Check each keyword live, three times.** Run the checks on different days. For every run record: Overview shown (yes, no, failed), cited URLs in order, whether your domain is cited and at which position, and which competitors are cited. Treat "no Overview" and "the check failed" differently; retry failures once.
3. **Score how often it triggers.** Always (3 of 3), sometimes (1–2), never (0). Overviews vary from day to day: one run is not a finding.
4. **Place each keyword.** Use your organic position and citation rate (cited in how many of the runs where an Overview appeared):

   | | Cited in most runs | Rarely or never cited |
   |---|---|---|
   | **You rank 1–10** | Defend: keep the page current | Fix: rewrite the answer section of the ranking page |
   | **You rank 11+ or not at all** | Bonus: note which page is cited | Gap: plan content, or ignore if low value |

5. **Read the cited pages for the "fix" and "gap" rows.** For the top 10 by volume, note what the cited pages have that yours lacks: a direct answer in the first lines, a list or table, a definition, fresher dates, a source the engine trusts. This feeds `aeo-page-optimizer` and the content plan.
6. **Measure the click impact.** For pages whose keywords trigger Overviews "always", compare Search Console CTR for the period before and after the Overview appeared (from the tracking history, or the earliest run). Add the Generative AI performance export if provided. Say which other changes happened in the same window.
7. **Set up tracking.** Load the "always" and "sometimes" keywords into AI Tracker as prompts, worded as typed, in one topic named for the market ("AI Overviews: US"), with Google AI Overviews and AI Mode as platforms and a weekly schedule. Ask before loading; prompts run on credits. Check the tracker's existing prompts for duplicates first.
8. **Report** in the format below, with the action list ordered by volume within each quadrant.

## Output

```markdown
## AI Overviews: <domain>, <country>, checks on <dates>
Keywords checked: <n> × 3 runs. Overview shown always: <n>; sometimes: <n>; never: <n>.
Your citation rate where an Overview appears: <x of y runs>.

### Keyword table
| Keyword | Volume | Your position | Overview (x/3) | You cited (x/runs) | Your cited URL | Top cited domains | Quadrant | Action |

### Who AI Overviews cite most
| Domain | Keywords cited for | Share of citations |

### Fix list (rank but not cited)
| Keyword | Your page | What cited pages do differently |

### Click impact
| Page | CTR before | CTR after | Overview since | Other changes |

### Tracking
Topic "<name>", <n> prompts, platforms Google AI Overviews and AI Mode, weekly from <date>.
```

## Quality checks

- Every keyword has three dated runs, or a note on why not.
- "No Overview" and "check failed" are never merged.
- Citation rates are counted over runs where an Overview appeared, and the denominator is shown.
- Positions and volumes name their source and date.
- CTR changes list other changes in the same window; no causal claim without them.
- Nothing was loaded into AI Tracker without the user's yes.

## Common mistakes

- **One run per keyword.** AI Overviews come and go and swap sources; a single check overstates both presence and absence.
- **Assuming rank 1 means cited.** Overviews often cite pages from positions 5–20, or pages that don't rank at all.
- **Tracking only head terms.** Long questions trigger Overviews more often than two-word keywords.
- **Blaming the Overview for every CTR drop.** Seasonality, title changes and new competitors move CTR too.
- **Mixing countries.** A US check says nothing about the UK; set the country on every run.
- **Leaving it as a one-off.** Without weekly tracking you can't tell whether a fix worked.

## Related skills

- `aeo-page-optimizer`: rewrite a "fix" page so AI Overviews can quote it.
- `ai-visibility-report`: citations and share of voice across all AI engines.
- `ai-prompt-set-builder`: a full tracked prompt set beyond keywords.
- `featured-snippet-optimizer`: the classic snippet on the same results page.
- `serp-landscape-analysis`: everything else on a results page that takes clicks.
