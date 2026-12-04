---
name: competitor-review-mining
description: "Mines competitors' G2 and Trustpilot reviews for what their customers praise and complain about: a sample by rating and date, every review coded into themes with polarity and segment, complaint and praise themes ranked by how often and how hard they hit, the trend over the last two half-years, switching stories, and the buyer phrases worth reusing, ending in attack angles you can prove and strengths you must match. Use when someone asks what customers hate about a competitor, for competitor review analysis, G2 or Trustpilot review mining, competitor weaknesses, why people switch from a competitor, or material for battlecards and comparison pages. Needs G2 and Trustpilot reviews: connect a scraper or the platforms' APIs, or paste an export."
license: MIT
compatibility: "Needs competitors' reviews from G2 and Trustpilot (Capterra, TrustRadius or app stores optional): a review scraper, a platform API where its terms allow it, or reviews pasted or exported by the user. Slate adds Brand Kit and Sheets for coding reviews in bulk, not G2 or Trustpilot data yet."
metadata:
  title: "Competitor review mining"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "G2 and Trustpilot reviews (scraper)"
  slate-tools: "get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet (Slate MCP); Brand Kit and Sheets in the Slate app. G2 and Trustpilot reviews are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/competitor-review-mining"
  author: "Slate"
  version: "1.0.0"
---

# Competitor review mining

Reads what competitors' own customers say about them on G2 and Trustpilot and turns it into ranked evidence: the complaints that recur, the praise you have to match, how both are moving, and the exact words buyers use. Each review is coded into themes with its rating, date and the reviewer's company size, so a complaint from three enterprise admins isn't drowned by fifty small-business five-star reviews. The output gives sales and marketing angles they can defend, each tied to quotes and counts, rather than a list of every negative thing anyone ever wrote.

> **Needs live data.** Competitors' G2 and Trustpilot reviews don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export.

## When to use

- "What do customers hate about <competitor>?", "mine <competitor>'s G2 reviews", "competitor weaknesses from reviews", "why do people leave <competitor>?", "review analysis for our battlecards", "what do reviewers love about them?"
- Before building battlecards, a comparison or alternatives page, or a positioning update; after a competitor's big release or price change.
- Twice a year per main competitor.
- Not for your own reviews: use `review-voc-mining`.
- Not for short praise to quote in your marketing: use `testimonial-finder`.
- Not for complaints in community threads: use `reddit-pain-points`.

## What you need

Required:
- **Competitors**: one to four, each with its G2 product page and Trustpilot page URLs. Check that the page is the right product: companies with several products have several G2 pages.
- **The reviews**: from a scraper, an export, or pasted text. Per review: site, rating, date, title, text (on G2: the "like best", "dislike" and "problems solved" answers), reviewer role, company size and industry where shown, and any labels such as verified, invited or incentivized.

Ask for, or assume and state:
- **Window**: default the last 24 months, analysed as two 12-month halves to show the trend.
- **Segment that matters**: small business, mid-market or enterprise, or a consumer audience. Default: your own core segment, with the others shown separately.
- **Your product's strengths and known gaps**, honestly. Attack angles only work where you're actually better. Brand Kit holds the positioning; ask about the gaps.

## Data and tools

- **In Slate:** G2 and Trustpilot reviews aren't in Slate yet, so the reviews come from the sources under "Without Slate". Slate covers the rest: Brand Kit gives competitors, your positioning and differentiators; Sheets holds hundreds of reviews and can code each one with AI columns (theme, polarity, severity, quote) that you then count and filter.
- **With the Slate MCP server:** review data isn't available through MCP. `get_brand_context` for competitors and positioning; `import_csv_to_sheet` to load the reviews; `manage_sheet_columns` to add the coding columns and `execute_sheet` to run them.
- **Without Slate:**
  - **A review scraper** for G2 and Trustpilot (several exist; check the sites' terms first).
  - **Platform APIs**: G2's API is built for a vendor's own reviews; Trustpilot offers an API that needs a key. Read the terms before using either for another company's reviews.
  - **By hand**: open the review pages, filter by rating, copy reviews into a sheet. 100 reviews per competitor takes about an hour.

How the two sites differ (say this in the report):
- **G2** is B2B, structured and leans positive, partly because vendors run review campaigns; its "dislike" answer is where the useful criticism sits, even in five-star reviews. Reviewer company size and role are usually shown.
- **Trustpilot** is mostly consumer and small business, open text, and leans to extremes: companies that invite reviews skew positive, companies that don't skew negative. Company replies show how they handle complaints.

## Procedure

1. **Check the pages and the base rate.** Note each competitor's overall rating and review count on each site at the capture date, and the share of reviews from the last 12 months. A product with few recent reviews gives thin evidence: say so.
2. **Sample.** Per competitor per site: every 1–3 star review in the window, plus the most recent 4–5 star reviews up to the same number again (at least 30). On G2, read the "dislike" answer of every review in the sample, including five-star ones. Cap at about 300 reviews per competitor.
3. **Code each review** into one or more themes from the codebook in `references/review-codebook.md`, each with polarity (praise or complaint), severity (minor, painful, deal-breaker), segment and date. Deal-breaker means the reviewer left, is leaving, or lost money, data or a customer. Code 20 reviews by hand first, then let an AI column code the rest and spot-check 10%.
4. **Pull out switching stories**: reviews that mention moving from or to another product, why, and what happened. These are the strongest evidence in the set.
5. **Rank complaints** by share of reviews mentioning the theme, weighted by severity (deal-breaker 3, painful 2, minor 1). Report the share and the count, never only a percentage. A theme needs at least 5 reviews, or 10% of the sample, to be called a pattern; below that it's an anecdote.
6. **Rank praise** the same way. Strong, frequent praise marks what buyers will expect from you too.
7. **Check the trend.** Compare each top theme's share in the last 12 months with the 12 before. A complaint that is fading may already be fixed: check their changelog before using it.
8. **Cut by segment.** Show the top themes for your core segment separately. Enterprise complaints about permissions and support often vanish in an all-segment view.
9. **Match against your product.** For each top complaint: can you prove you do better (a feature, a policy, a customer story)? Yes = attack angle, with the proof named. No = leave it alone. For each top praise theme: do you match it? No = a risk to raise with product or sales.
10. **Collect buyer language**: 10–20 short phrases in reviewers' own words for the problems and outcomes, for copy and sales talk.

## Output

```markdown
## Competitor review mining: <competitors>, <window>, captured <date>
Sources: G2, Trustpilot (<scraper / export / by hand>). Reviews coded: <n per competitor per site>.

### Snapshot
| Competitor | Site | Rating shown | Reviews shown | In window | Sampled | Share incentivized or invited |

### Top complaints (per competitor)
| Theme | Reviews (n, %) | Severity mix | Trend vs prior 12 months | Segment most affected | Quote (short, role, size, date, link) |

### Top praise (per competitor)
| Theme | Reviews (n, %) | Trend | Quote |

### Switching stories
| From / to | Why (reviewer's words) | n | Link |

### What we do with it
- Attack angles (complaint we can prove we solve, with the proof): …
- Strengths we must match: …
- Fading complaints not to use: …

### Buyer language
- "<phrase>" (<competitor> reviewer, <role>, <date>)

### Limits
Sample sizes, site bias, themes below the pattern threshold.
```

## Quality checks

- Every count shows n and the sample it comes from; every percentage has its n beside it.
- Every quote is short, exact, dated, linked, and attributed by role and company size only, never by the reviewer's name.
- Themes under 5 reviews (or 10% of the sample) are labelled anecdotes.
- Incentivized, invited and verified labels are recorded and the share reported.
- Each attack angle names your proof; none rests on a complaint the competitor has visibly fixed.
- Ratings and review counts carry the capture date.

## Common mistakes

- **Reading only the one-star reviews.** They're the loudest, not the most typical. G2's "dislike" answers in good reviews often hold the sharper, fairer criticism.
- **Treating the star rating as the finding.** A 4.6 says little. The themes and how they're moving say what to do.
- **Old complaints as current weaknesses.** A theme that peaked two years ago may be fixed. Check the trend and their release notes.
- **Attacking where you're no better.** Sales will be asked to prove it. Only use a complaint you can answer with evidence.
- **Pasting reviews into public marketing.** Reviews are the reviewers' words on the site's pages. Paraphrase for public use, quote only short excerpts internally, and check the site's terms.
- **Mixing segments.** A small-business complaint about price and an enterprise complaint about permissions need different responses.

## Related skills

- `battlecard-builder`: turn the attack angles and must-match strengths into sales battlecards.
- `alternatives-page-builder`: an honest comparison page built on these findings.
- `review-voc-mining`: the same method on your own reviews.
- `competitive-positioning`: decide where to compete using this evidence.
- `reddit-pain-points`: complaints in community threads, often franker than review sites.
- `competitor-teardown`: their site, pricing and messaging, to set next to what customers say.
