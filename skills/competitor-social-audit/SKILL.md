---
name: competitor-social-audit
description: "Audits competitors' organic social on LinkedIn, X, Instagram and TikTok: posting cadence, the topics and formats they use, median engagement rate on one stated formula, the posts that beat each account's own median and why, the executives who carry the brand, and the topics and formats nobody in the set owns, ending in three to five moves for your own channels. Use when someone asks what competitors post on social, for a competitor social media audit, a social benchmark against rivals, which content works for competitors on LinkedIn or TikTok, social share of voice, or content gaps on social. Needs social platform data: connect a scraper or the platforms' APIs, or paste exports."
license: MIT
compatibility: "Needs recent posts with their dates and public engagement counts from LinkedIn, X, Instagram and TikTok: a social data scraper, the platforms' APIs where they allow it, a social analytics tool's export, or posts captured by hand. Slate adds Brand Kit, Sheets and YouTube research, not LinkedIn, X, Instagram or TikTok data yet."
metadata:
  title: "Competitor social audit"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "Social platform data (scraper or API)"
  slate-tools: "get_brand_context, import_csv_to_sheet, execute_sheet (Slate MCP); Brand Kit, Sheets and YouTube research in the Slate app. LinkedIn, X, Instagram and TikTok data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/competitor-social-audit"
  author: "Slate"
  version: "1.0.0"
---

# Competitor social audit

Shows what each competitor does on LinkedIn, X, Instagram and TikTok and what actually earns attention: how often they post, which topics and formats they rely on, how their posts perform against their own typical post, and which people carry the brand. Every account is measured with one engagement formula, compared on medians rather than totals, and read against its own baseline, so a big account doesn't look better just for being big. The audit ends with the topics and formats nobody in the set owns and the moves that follow, not a table of follower counts.

> **Needs live data.** Posts and engagement counts from LinkedIn, X, Instagram and TikTok don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export.

## When to use

- "What are competitors posting?", "audit our competitors' LinkedIn", "benchmark our social against rivals", "what works for <competitor> on TikTok?", "social content gaps", "who's winning on social in our space?"
- Before setting social pillars for a quarter, entering a new platform, or when a competitor's social presence suddenly grows.
- Twice a year, or quarterly in a fast-moving category.
- Not for mentions of you or your category by other people: use `social-listening-digest`.
- Not for one account's standout posts in depth: use `outlier-content-research`.
- Not for competitors' paid ads: use `competitor-ad-intelligence`.

## What you need

Required:
- **Competitors**: three to five, with their official handles per platform. Default to Brand Kit's competitors; find handles from the links on each competitor's website.
- **Platforms**: which of LinkedIn, X, Instagram and TikTok matter for this audience. Default: LinkedIn and X for B2B; Instagram and TikTok for consumer brands; any platform where a competitor posts weekly.

Ask for, or assume and state:
- **Window**: default the last 90 days, or the last 30 posts per account, whichever gives fewer posts.
- **People to include**: founders or executives who post about the company. On LinkedIn these often outperform the company page. Default: up to two per competitor who post at least twice a month.
- **Your own accounts**, measured the same way, so you sit in the benchmark.
- **Goal**: awareness, community, demand or hiring. It decides which metric leads the readout.

## Data and tools

- **In Slate:** LinkedIn, X, Instagram and TikTok data aren't in Slate yet, so posts come from the sources under "Without Slate". Slate covers the rest: Brand Kit gives competitors and your own positioning to compare against; Sheets holds the post log and can tag every post's topic and format with an AI column; Research in the app searches YouTube and reads a video's details and transcript, if competitors' YouTube matters too.
- **With the Slate MCP server:** social platform data isn't available through MCP. `get_brand_context` for competitors; `import_csv_to_sheet` to load the post log; `execute_sheet` to run AI tagging columns over it. YouTube research is in the app only.
- **Without Slate:**
  - **Scrapers** for each platform return posts with dates and public counts; check each platform's terms first.
  - **Platform APIs** are narrow: Instagram's Graph API can read another business or creator account's public posts with like and comment counts when you query from your own business account; X's API has paid tiers; LinkedIn's API doesn't give other companies' posts; TikTok's Research API is limited to approved researchers.
  - **A social analytics tool's competitor report**, exported as CSV.
  - **By hand**: 30 posts per account is about 15 minutes. Copy date, format, first line, reactions, comments, shares or reposts, and views where shown.

What each platform shows publicly (others can't see impressions, saves, profile visits or clicks):

| Platform | Public counts per post | Engagement rate to use |
|---|---|---|
| LinkedIn | reactions, comments, reposts | (reactions + comments + reposts) ÷ followers |
| X | likes, replies, reposts, views | (likes + replies + reposts) ÷ views |
| Instagram | likes (sometimes hidden), comments, plays on Reels | (likes + comments) ÷ followers |
| TikTok | likes, comments, shares, views | (likes + comments + shares) ÷ views |

Use one formula per platform for every account, and never compare rates across platforms: follower-based and view-based rates differ by an order of magnitude. Formulas and sampling rules: `references/social-benchmark-method.md`.

## Procedure

1. **Confirm the accounts.** For each competitor and platform, the official handle (linked from their website), follower count with the capture date, and the executives you'll include. Drop accounts with no post in the window and say so.
2. **Collect the posts** in the window: URL, date, format, first line or caption summary, the public counts above, whether it's a repost, and whether it's marked as an ad or partnership. Leave out reposts of other people's content from engagement figures; count them for cadence only.
3. **Cadence.** Posts per week, the share of weeks with no post, and the formats used. Note any change of pace inside the window (a launch burst, a long silence).
4. **Tag every post** with one topic pillar and one format from the reference list: product, customer proof, how-to, point of view, industry news, company or culture, hiring, events, offers, entertainment. Tag carefully on 20 posts by hand, then let an AI column tag the rest and spot-check 10%.
5. **Engagement.** Per account: median engagement rate and median interactions per post. Use medians, because one viral post skews the average. Per pillar and per format: the median for that account, so you can see what works for whom.
6. **Find the outliers**: posts at three times or more the account's own median. Read each one and write one line on why it likely worked (topic, hook, format, person, timing). These teach more than any average.
7. **People versus page.** On LinkedIn, compare each executive's median interactions with the company page's. If people outperform the page, the competitor's real channel is its people.
8. **Compare the set.** One table per platform: posts per week, median rate, top pillar by volume, top pillar by engagement, top format. Then the gaps: pillars and formats nobody posts, pillars everyone posts but nobody does well, and where your own accounts sit.
9. **Write the moves.** Three to five, each naming the evidence (an outlier pattern, a gap, a format that works across competitors), what to do, on which platform, and the number that would show it working after 60 days.

## Output

A report plus the post log (CSV or a sheet).

```markdown
## Competitor social audit: <competitors>, <platforms>, <window>
Data: <scraper / export / by hand>, captured <date>. Posts analysed: <n>.

### Headline
3 sentences: who gets attention and why, the biggest gap, the first move.

### Benchmark by platform (one table per platform)
| Account | Followers | Posts/week | Weeks with no post | Median engagement rate (formula) | Median interactions | Top pillar (volume) | Top pillar (engagement) | Top format |

### What works (outliers, 3x+ the account's median)
| Account | Post link | Date | Pillar | Format | Multiple of median | Why it likely worked |

### People versus page (LinkedIn)
| Competitor | Page median interactions | Executive | Executive median interactions |

### Gaps
- Nobody posts: <pillar / format>
- Everyone posts, nobody does well: <pillar>
- Where we stand: <one line per platform>

### Moves
| # | Evidence | What to do | Platform | Success measure (60 days) |
```

## Quality checks

- Every account has a capture date, a follower count and a stated window.
- One engagement formula per platform, written in the table header, used for every account including yours.
- Medians, not averages; sample size shown per account. Accounts with fewer than 10 posts in the window are marked "too few posts".
- No impressions, reach, clicks or follower growth claimed for competitors unless two dated snapshots exist.
- Every outlier links to the post.
- Ads, partnerships and reposts are marked, not mixed into organic engagement.

## Common mistakes

- **Benchmarking follower counts.** Size says little about what works. Compare rates and each account against its own median.
- **Mixing denominators.** A view-based TikTok rate next to a follower-based LinkedIn rate looks like a finding and isn't one.
- **Averages.** One post with 50,000 views makes an account look ten times better than it usually is.
- **Ignoring the people.** In B2B the founder's profile often carries more reach than the company page. Audit both.
- **Counting boosted posts as organic.** Paid reach inflates engagement. Mark them and leave them out of medians.
- **Stopping at description.** "They post three times a week" is not a finding. The outliers and the gaps are.

## Related skills

- `social-listening-digest`: what other people say about you, competitors and the category.
- `outlier-content-research`: go deeper on the posts and videos that beat an account's average.
- `linkedin-content-calendar`: turn the moves into a month of posts.
- `founder-brand-strategy`: when executives outperform the company page.
- `competitor-ad-intelligence`: the paid side of the same competitors.
- `competitor-weekly-digest`: ongoing watch on what competitors ship and say.
