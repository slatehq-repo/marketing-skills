---
name: competitor-ad-intelligence
description: "Reads the ads competitors run on Meta (Facebook, Instagram) and LinkedIn from the public ad libraries and turns them into a pattern report: every ad captured with its link, start date, versions, format and landing page; variants grouped into concepts; long-running concepts flagged; angle, offer and format mix compared across competitors; the white space nobody runs; and three to five tests for your own ads. Use when someone asks what ads a competitor is running, for a competitor ad teardown, Meta Ad Library or LinkedIn Ad Library research, the angles and offers competitors use in paid social, or creative ideas before a new test round. Needs Meta and LinkedIn ad library data: browse the public libraries by hand, connect a scraper, or paste an export."
license: MIT
compatibility: "Needs ads from Meta's Ad Library and LinkedIn's Ad Library: captured by hand from the public websites, by an ad library scraper, through Meta's Ad Library API (EU and political ads only), or pasted by the user. Web fetch for landing pages helps. Slate adds landing-page reading, Brand Kit, Sheets and Google Ads auction insights, not ad library data yet."
metadata:
  title: "Competitor ad intelligence"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "Meta and LinkedIn ad library data (scraper)"
  slate-tools: "get_brand_context, web_research, screenshot_page, import_csv_to_sheet (Slate MCP); Brand Kit, Web research, Sheets and Google Ads in the Slate app. Meta and LinkedIn ad library data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/competitor-ad-intelligence"
  author: "Slate"
  version: "1.0.0"
---

# Competitor ad intelligence

Turns competitors' Meta and LinkedIn ads into evidence a paid social or product marketing team can act on. Every ad is captured from the public ad libraries with its link, start date and number of versions; variants are grouped into concepts, so ten image swaps count as one idea; and each concept is coded by angle, offer, format and funnel stage. The report shows which concepts each competitor keeps paying for, what the whole category repeats, what nobody runs, and the tests worth trying. A generic attempt guesses spend from ad counts and calls the newest ad a winner; this one sticks to what the libraries show and labels every inference.

> **Needs live data.** Ads from Meta's Ad Library and LinkedIn's Ad Library don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export. Both libraries are public websites, so for three to five competitors you can also capture the ads by hand.

## When to use

- "What ads is <competitor> running?", "tear down their Meta ads", "check the LinkedIn Ad Library for <competitor>", "what offers do competitors push in paid social?", "find ad angles nobody uses", "ideas for our next creative test round".
- Before planning a paid social quarter or a launch campaign, or when a competitor suddenly seems to be everywhere in the feed.
- Quarterly. Two captures four or more weeks apart show what a competitor kept, stopped and scaled.
- Not for writing your own Meta ad concepts: use `meta-ads-creative-concepts`, with this report as input.
- Not for checking your own ads against their landing pages: use `ad-landing-message-match`.
- Not for a competitor's whole site, pricing and funnel: use `competitor-teardown`.

## What you need

Required:
- **Competitors**: three to five names with their domains. Default to the competitors in Brand Kit or the brief.
- **Country**: both libraries filter by where ads were shown, and Meta lists results per country. Default to the main market and state it.

Ask for, or assume and state:
- **Platforms**: Meta, LinkedIn or both. Default: both for B2B; Meta only for consumer brands unless the competitor also sells to businesses.
- **Purpose**: angle ideas for your own tests, a threat check (are they naming you or chasing your segment?), or an offer benchmark. Default: angle ideas.
- **Your own recent ads or tested angles**, so the test ideas aren't repeats.
- **A previous capture**, if one exists, to report change over time.

## Data and tools

- **In Slate:** Meta's and LinkedIn's ad libraries aren't in Slate yet, so the ads come from the sources under "Without Slate". Slate covers the rest: Brand Kit gives the competitor list, your positioning and your own offers; Web research reads each ad's landing page; Screenshot keeps a dated image of it; Sheets holds the capture and can code every ad with an AI column; Google Ads (app only) shows auction insights, meaning which competitors appear in your search auctions and how often. That shows their presence in search ads, not social, and only on keywords you bid on too.
- **With the Slate MCP server:** ad library data isn't available through MCP. `get_brand_context` for competitors and positioning; `import_csv_to_sheet` to load the capture; `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "headline, subheadline, offer, primary call to action, form fields, proof shown" for each landing page; `screenshot_page` with `screenshot_type: "aboveTheFold"`. Google Ads auction insights are in the app only.
- **Without Slate:**
  - **Meta Ad Library** (facebook.com/ads/library): search the advertiser's Page, set the country, ad category "All ads". Each ad shows its library ID, the date it started running, the platforms, whether it has multiple versions, the creative and the link. Outside the EU only active commercial ads are listed; ads shown in the EU stay listed for a year, with reach and targeting details. Spend and impressions appear only for political and issue ads.
  - **LinkedIn Ad Library** (linkedin.com/ad-library): search by advertiser, keyword, country and date range. It lists recent ads, including ones that have stopped, with format and run dates; for ads shown in the EU it adds impression ranges and the targeting categories used.
  - **Meta's Ad Library API** returns only political and issue ads and ads shown in the EU. Scrapers exist for both libraries; check each platform's terms first.
  - **By hand**: copying text and taking screenshots for five competitors and up to 50 ads each takes an hour or two, and is the most reliable path.

## Procedure

1. **Resolve each advertiser.** Find the exact Meta Page and LinkedIn company page behind each brand, plus any product, regional or sub-brand pages that also advertise. Keyword searches catch other advertisers that use the same words, so search by advertiser and confirm the ads link to the competitor's domain. Write down each page name and URL.
2. **Capture every ad in scope.** One row per ad: platform, library link or ID, advertiser page, country, status, start date (and end date where shown), days running at capture, versions, format, primary text, headline, call-to-action button, landing URL, visible offer, language and capture date. Cap at 50 ads per competitor per platform; above that, take every ad running 30 days or more plus the 20 newest, and say so. Column definitions: `references/ad-capture-and-coding.md`.
3. **Group ads into concepts.** Ads with the same message and offer that differ only in image, video cut, headline wording or audience are one concept with several variants. Count concepts, not ads: an advertiser with 40 ads may be running four ideas.
4. **Code each concept** by angle, offer, format, funnel stage, persona or segment named, and proof type, using the codebook in the reference so every competitor is coded the same way. Set aside hiring and employer-brand ads (they belong to `competitor-hiring-signals`) and count event or webinar promotions separately.
5. **Read longevity, and label it.** Active for 30 days or more = **durable**: the advertiser keeps paying for it, the best public sign that it works. Started in the last 14 days = **new test**. Three or more variants of one concept = **active testing** on that idea. A long-running ad can also be a small always-on retargeting ad, so write "durable", never "winning". Never estimate spend, impressions or results from ad counts; quote only the ranges a library shows, with their label.
6. **Read the landing pages** behind every durable concept and every distinct offer: does the headline keep the ad's promise, what's the offer, is it gated, how many form fields, is pricing shown, what proof appears (logos, numbers, ratings). Note any mismatch between ad and page.
7. **Compare across competitors.** Per competitor: concepts, share of each angle, offer mix, format mix, personas named. Across the set: angles three or more competitors run (crowded), angles nobody runs (white space), and anything aimed at you: your brand named, "alternative to" or comparison angles, or your core segment called out.
8. **Compare with the last capture**, if there is one: concepts kept, stopped and new; offers changed; formats shifted. A concept that survived both captures is the strongest signal in the report.
9. **Turn it into three to five tests** for your own ads. Each one names the gap or pattern it answers, the angle, the offer, the format, the proof you'd use, and the metric that would show it worked. Adapt the idea to your own proof; never copy wording or creative.

## Output

A short report plus the capture sheet (CSV or a sheet) with one row per ad and a concept ID.

```markdown
## Competitor ads: <competitors>, <country>, captured <date>
Sources: Meta Ad Library, LinkedIn Ad Library (<by hand / scraper / export>). Ads: <n>; concepts: <n>.

### Headline
3 sentences: what the category bets on, the clearest gap, anything aimed at us.

### By competitor
| Competitor | Platform | Ads | Concepts | Durable | New tests | Top angle | Main offer | Main format |

### Durable concepts (active 30+ days)
| Competitor | Concept (one line) | Angle | Offer | Format | Days running | Variants | Landing page | Library link |

### Patterns
- Crowded (3+ competitors): <angle or offer>
- White space: <angle, offer or format nobody runs>
- Aimed at us: <ads naming us or our segment, or "none found">
- Changes since <last capture>: <kept / stopped / new>

### Tests for us
| # | Gap it answers | Angle | Offer | Format | Proof we'd use | Success metric |

### Limits
What the libraries don't show (spend, results, most targeting outside the EU) and anything not captured.
```

## Quality checks

- Every ad has a library link or ID, a country and a capture date.
- Counts are concepts with variant counts, not raw ads presented as ideas.
- No spend, impression, click or conversion figures except ranges a library displays, labelled with their source.
- "Durable", "new test" and "active testing" follow the thresholds above, and none is called a winner.
- Each competitor's pages were confirmed by the landing domain, not matched by name alone.
- Hiring and employer-brand ads are excluded from angle counts.
- Each test idea points to a row or pattern in the report.

## Common mistakes

- **Reading ad count as budget.** Forty ads can be one cheap concept with many image swaps. The libraries don't show commercial spend.
- **Calling the longest-running ad the best one.** It may be a small always-on ad. Durable is a signal, not a result.
- **Treating variants as separate ideas.** Group first, or one heavily tested concept looks like a whole strategy.
- **Keyword search noise.** Searching a common word pulls in unrelated advertisers. Search by advertiser and check the domain.
- **Forgetting the country filter.** Meta lists ads per country; an empty result in one market says nothing about another.
- **Copying hooks.** Lifting a competitor's line makes you sound like them and can raise trademark issues. Take the gap, not the words.
- **One snapshot as strategy.** A single capture shows this week. Repeat after four or more weeks before calling a shift.

## Related skills

- `meta-ads-creative-concepts`: write your own Meta concepts from the gaps found here.
- `linkedin-ads-plan`: targeting, formats and copy for your LinkedIn ads.
- `paid-social-test-plan`: structure the tests this report suggests.
- `ad-landing-message-match`: check your own ads against their landing pages.
- `competitor-teardown`: the competitor's site, pricing and funnel in one read.
- `competitor-weekly-digest`: keep watching what competitors ship, say and spend each week.
