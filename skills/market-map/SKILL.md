---
name: market-map
description: "Builds a landscape of the players in a market: vendors and substitutes gathered from several independent sources, each classified from its own pages by the segment it serves, its approach and its price band, grouped into direct, adjacent and substitute tiers, and drawn as a segment-by-approach grid and a positioning map, with empty spaces tested before they are called white space. Use when someone asks for a market map, a competitive landscape, who the players are in a category, how a market is segmented, where the white space is, or a landscape slide for a board, investor or strategy deck."
license: MIT
compatibility: "Any AI agent. Web search and page fetch are needed to find and check the players; without them the map covers only the companies the user names. Scale signals such as traffic estimates need an SEO data tool and are optional."
metadata:
  title: "Market map"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, competitor_research, get_brand_context (Slate MCP); Web research, Live AI search, Semrush and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/market-map"
  author: "Slate"
  version: "1.0.0"
---

# Market map

Shows who plays in a market and how they differ, on axes a buyer would recognise: who each player serves, how it solves the problem and what it costs. Players come from several independent sources (search results, AI-engine answers, comparison articles, alternatives pages, your own deals), so the map doesn't stop at the five names everyone already knows, and every placement cites the player's own page. Empty cells are tested for demand before anyone calls them white space. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your category and competitors.

## When to use

- "Market map for <category>", "competitive landscape", "who are the players in <market>", "how is this market segmented", "where's the white space", "a landscape slide for the board deck", "we're entering <market>: who's there".
- Before positioning work, a market entry, a fundraise or a category narrative.
- Not for a deep comparison with a few named rivals: use `competitive-positioning`.
- Not for how big the market is: use `market-sizing`.
- Not for one competitor in depth: use `competitor-teardown`.

## What you need

Required:
- **The market boundary**: the buyer and the job, not just a category label ("tools mid-market SaaS marketing teams use to plan and publish content"), plus the geography.
- **The purpose**: internal strategy, an investor or board slide, or sales enablement. It sets depth and format.

Ask for, or assume and state:
- **Known players**: Brand Kit competitors or the user's list.
- **Your own product** on the map, or a neutral map without it. Default: include it, placed by the same rules.
- **Axes** the user cares about. Default: segment served by approach, with each player's price band.
- **Depth**: quick (15–25 players) or full (40 or more). Default: quick.

## Data and tools

- **In Slate:** Brand Kit gives your category, ICP and known competitors. Web research runs the category searches and reads each player's homepage, pricing and customer pages. Live AI search shows which brands ChatGPT, Perplexity, Gemini and others name for category questions, a fast check for players you missed and for who the engines treat as leaders. Semrush gives estimated traffic per domain, a rough proxy for relative scale.
- **With the Slate MCP server:** `get_brand_context` for your side. `web_research` with `action: "google_search"` for queries such as "best <category> software", "<category> for <segment>", "<leader> alternatives" and "<category> landscape"; `action: "scrape"` with `extract_mode: "json"` and a prompt asking for audience, category claimed, approach, entry price, pricing model and named customers; `action: "llm_search"` with a buyer question per segment. `competitor_research` with `view: "overview"` for traffic as a scale proxy.
- **Without Slate:** the agent's web search and fetch. Review-site category lists and analyst lists often block plain fetches, so ask the user to paste them. Without an SEO data tool, use public scale signals (team size stated on the company's site, announced funding) and label them.

## Procedure

1. **Draw the boundary.** Write the buyer, the job, the geography and what's in or out (for example: suites with a content planning module are in; agencies are shown as substitutes). Without a boundary the map keeps growing.
2. **Collect candidates from at least four sources**: known players; results for 5–10 category and segment searches; "<leader> alternatives" pages and comparison articles; AI-engine answers to buyer questions per segment; review-site category lists (pasted); your own deal notes. Record which sources named each candidate. Three or more sources make a core player; a player named once gets a check that it's real and active.
3. **Screen.** Drop dead products (no updates in a year, broken site), players outside the boundary and duplicates (one company with two brands becomes one row). Keep substitutes (spreadsheets, agencies, in-house builds, a general tool bent to the job) as their own group.
4. **Classify each player from its own pages**, with the URL:
   - **Segment served**: company size (SMB, mid-market, enterprise), vertical if specialised, the buying role.
   - **Approach**: suite or point tool; self-serve, sales-led or service-heavy; the core method (for example template-based, AI-first, marketplace).
   - **Price band**: entry price and model ("free plan; paid from <price> per seat a month", "contact sales only"). Set the band limits for this market from the prices you found and state them.
   - **Tier**: direct (same buyer, same job, similar approach), adjacent (same buyer with partial overlap, or the same job for a different buyer) or substitute.
   - **Scale signal** (optional): traffic estimate or team size band, labelled with its source.
   Anything the pages don't show stays "not stated". A logo wall alone doesn't establish a segment.
5. **Choose axes that separate players.** Try two or three pairs and keep the one that spreads players most and that a buyer would recognise. Price against features rarely works, since everyone claims many features. Pairs that usually work: segment by approach; self-serve to sales-led by point tool to suite; horizontal to vertical by SMB to enterprise. Write the rule for placing a player on each axis.
6. **Draw the map**: a grid (rows are segments, columns are approaches, cells list players), a two-by-two on the chosen axes with each player's price band, and the tier list.
7. **Test the empty spaces.** For each empty or thin cell, ask why: nobody wants it (no search demand, no buyer mentions, AI answers never ask for it), it's hard to serve profitably, or it's unserved. Only the last, with evidence of demand, counts as white space. Otherwise label it a hypothesis and name the evidence that would confirm it.
8. **Write observations.** Three to six: where players crowd, which approach is gaining (new entrants, funding and launches in the last 12 months, with sources), where you sit, and the open questions.

## Output

```markdown
## Market map: <market>, <geography>, <date>
Boundary: <buyer, job, in and out>. Sources: <list>. Players: <N> (<N> direct, <N> adjacent, <N> substitutes).
Axis rules: <how X and Y were judged>. Price bands: <limits used>.

### Grid: segment by approach
| Segment \ Approach | <approach A> | <approach B> | <approach C> |
| SMB | <players> | | |
| Mid-market | | | |
| Enterprise | | | |

### Positioning map: <axis X> by <axis Y>
| Player | X | Y | Price band |

### Players
| Player | Tier | Segment | Approach | Entry price and model | Scale signal | Named by (sources) | URL, checked |

### White space (tested)
| Gap | Evidence of demand | Why it may be empty | Verdict: white space / hypothesis / no demand |

### Observations
```

For slides, add a Mermaid `quadrantChart` block of the two-by-two. Positions on it are judgements made with the stated axis rules.

## Quality checks

- The boundary is written down and every player fits it.
- Each player was named by at least one source and checked on its own site, with URL and date.
- Segment, approach and price come from the player's own pages or say "not stated".
- Substitutes appear, not only software vendors.
- The axis rules are stated, so someone else would place players the same way.
- Every white-space claim has demand evidence or is labelled a hypothesis.
- Your own product, if shown, is placed by the same rules as everyone else.

## Common mistakes

- **Logo soup.** A wall of logos without axes says nothing. Every player needs a position and a reason.
- **Only the famous names.** Leaders are easy to list; new entrants and vertical specialists are what move a market. Use several sources.
- **Price against features.** Everyone claims features. Pick the axes buyers use to choose.
- **White space as wishful thinking.** An empty cell is often empty for a reason. Test demand first.
- **Putting yourself in the best corner.** Apply the same rules to your product, or leave it off.
- **A map that never changes.** Date it and refresh it at least twice a year.

## Related skills

- `market-sizing`: how big each segment on the map is.
- `competitive-positioning`: compare yourself with the direct tier in depth.
- `competitor-teardown`: a full read of one player.
- `category-narrative`: frame the category story once the map is clear.
- `industry-trend-report`: the trends moving players across the map.
- `icp-and-personas`: define the segment you choose to win.
