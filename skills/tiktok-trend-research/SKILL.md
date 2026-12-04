---
name: tiktok-trend-research
description: "Finds the TikTok sounds, formats, hashtags and memes rising in your niche right now, places each on a stage from emerging to fading with dated evidence, runs four gates (fit, safety, music rights, time to ship) and turns the ones that pass into ready-to-film ideas with the hook, the beat to keep, your twist and a post-by date. Use when someone asks what's trending on TikTok, which TikTok trends to jump on, trending sounds for a brand, TikTok content ideas, whether a trend fits the brand, or how to ride a trend without looking late. Needs TikTok data: browse TikTok Creative Center by hand, connect a scraper, or paste exports."
license: MIT
compatibility: "Needs current TikTok data for your country and niche: trending hashtags, sounds and videos with dates and view counts, from TikTok Creative Center (free, browsed by hand), a TikTok scraper, or exports pasted in. Slate adds Brand Kit, web research and Sheets, not TikTok data yet."
metadata:
  title: "TikTok trend research"
  category: "Social media and community"
  requires: "data"
  data-needed: "Social platform data (scraper or API)"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, execute_sheet (Slate MCP); Brand Kit, Web research and Sheets in the Slate app. TikTok data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/tiktok-trend-research"
  author: "Slate"
  version: "1.0.0"
---

# TikTok trend research

Tells a brand which TikTok trends in its niche are worth riding this week, which to watch and which to skip, with the evidence for each. Every candidate is captured with example videos, a first-seen date and a measured direction, placed on a stage from emerging to fading, and run through four gates before anyone films: does it fit, is it safe, may a brand use the sound, and can the team ship before the window closes. A generic attempt lists trends from memory, which are weeks or months stale by the time anyone reads them; this one names nothing it hasn't seen on the platform this week.

> **Needs live data.** TikTok's trending sounds, hashtags and videos, with their dates and view counts, don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export. TikTok Creative Center's trend pages are public, so for one niche you can also capture the data by hand in about 30 minutes.

## When to use

- "What's trending on TikTok in our space?", "which trends should we jump on?", "trending sounds we can use", "TikTok ideas for this week", "is this trend a fit for us?", "we keep posting trends too late".
- Weekly for brands that post on TikTok three or more times a week; fortnightly otherwise.
- Not for rising topics across search, news and forums: use `industry-trend-report`.
- Not for reacting to today's news story: use `newsjacking-planner`.
- Not for the posts that beat one account's own average: use `outlier-content-research`.

## What you need

Required:
- **Niche and audience**: what the brand sells and who watches, in a sentence each.
- **Country**: trends differ by market. Default to the main market and say so.
- **Account type**: business account or a creator or employee account. Business accounts can use only sounds cleared for commercial use.

Ask for, or assume and state:
- **Time to ship**: how fast the team can film and post after a "go". Default 48 hours.
- **Who is on camera** and what they're comfortable doing (talking to camera, skits, voiceover over product footage, no faces).
- **Guardrails**: topics, humour and claims the brand avoids. Default to Brand Kit's voice.
- **Accounts to watch**: 5–10 creators the audience follows. If missing, find them in step 2.

## Data and tools

- **In Slate:** TikTok data isn't in Slate yet, so trends come from the sources under "Without Slate". Brand Kit gives the audience, voice and guardrails for the fit and safety gates. Web research runs Google searches for a trend's origin and any controversy around it. Sheets holds the trend log and can tag each candidate with an AI column.
- **With the Slate MCP server:** TikTok data isn't available through MCP. `get_brand_context` for the audience and voice; `web_research` with `action: "google_search"` for a trend's origin and news; `import_csv_to_sheet` to load a trend log and `execute_sheet` to run tagging columns over it.
- **Without Slate:**
  - **TikTok Creative Center** (free, public): trend pages for hashtags, songs, creators and top videos by country, over the last 7, 30 or 120 days, with an option to show only songs approved for business use. Browse it by hand or with a scraper.
  - **TikTok search** for 5–10 niche phrases, filtered to recent videos, and the latest 20 videos of the accounts you watch.
  - **A TikTok scraper** that returns videos with dates, views, likes, comments, shares and the sound used. Check TikTok's terms first.
  - TikTok's Research API is limited to approved researchers, so most teams use the routes above.

## Procedure

1. **Ground the brief.** Write five lines: niche, audience, country, account type, time to ship. Confirm anything you inferred before collecting.
2. **Collect candidates** from three places, for the chosen country:
   - Creative Center: the top 20 hashtags and songs over 7 days, filtered to your industry where the filter exists, and the 7-day list compared with the 30-day list.
   - Niche search: the most recent videos for each niche phrase; note any sound, format or joke that appears in three or more of them.
   - Watched accounts: formats that two or more of them used in the last 14 days.
   Aim for 15–30 candidates. Name nothing you haven't seen in at least three videos posted in the last 14 days.
3. **Log each candidate**: name, type (sound, format, hashtag, meme or topic), three example video links with dates, first-seen date, the measure you can see now and the same measure a week earlier (views on the hashtag, videos using the sound, or its rank), whether the sound is approved for business use, and which niche accounts used it.
4. **Place each on a stage** with the rules in `references/trend-stages-and-gates.md`: emerging, rising, peaking, saturated or fading. Week-on-week change decides it, not the all-time total: a hashtag with billions of lifetime views can be dead. Formats usually last weeks to months, sounds and memes days to a few weeks; treat that as a rule of thumb and let the dates decide.
5. **Run the four gates** in order, and stop at the first fail:
   - **Fit**: could a viewer tell why this brand, specifically, did it? If the only link is "it's trending", skip.
   - **Safety**: no tragedy, disaster or death; no divisive political moment; nothing that mocks a person or group; check the origin with a Google search, because some trends start in harm.
   - **Rights**: a business account uses a sound only if it's cleared for commercial use, or uses original audio. A popular song a creator uses freely is usually off limits for a brand.
   - **Time to ship**: the stage must still be emerging or rising on the day the video can go out. If time to ship is longer than 48 hours, skip sound and meme trends and work only with formats.
6. **Tear down each trend that passes**: the recognisable beat (the setup, the cut, where the punchline lands), what the native joke or payoff is, and how long the typical version runs.
7. **Write two or three ideas per trend**: the hook in the first two seconds (spoken line, on-screen text and opening shot together), the beat to keep, the twist only this brand could add, who is on camera, length, the sound (cleared title or original audio), the caption idea, and a post-by date.
8. **Rank** the go trends: rising before emerging (proof of lift), then fit, then effort. Keep trend rides to about a quarter of the posting plan; the rest stays on the brand's own formats.
9. **Write the watch and skip lists** with one-line reasons, so next week starts from them.

## Output

```markdown
## TikTok trends: <niche>, <country>, week of <date>
Sources: Creative Center (<windows>), search (<n> phrases), <n> watched accounts. Captured <date>.

### Go this week
| Trend | Type | Stage (evidence) | Examples | Sound cleared for business? | Fit | Post by |

#### <Trend>: idea 1
- Hook (0–2 s): <spoken line> / <on-screen text> / <opening shot>
- Beat to keep: <…>
- Our twist: <…>
- On camera: <…> · Length: <s> · Sound: <title or original audio>
- Caption idea: <…>

### Watch (could turn go next week)
- <trend>: <stage, what would change the call>

### Skip
- <trend>: <failed gate and why>
```

Also deliver the trend log (CSV or a sheet) with every candidate and its evidence.

## Quality checks

- Every trend has three example links posted in the last 14 days and a capture date.
- Every stage call rests on a week-on-week comparison, not an all-time total.
- Every go trend passed all four gates, and each sound's business-use status was checked, not assumed.
- No trend, view count or growth figure came from memory.
- Each idea has a twist specific to the brand and a post-by date inside the window.
- Skipped trends carry a reason.

## Common mistakes

- **Trends from memory.** Anything an AI model "knows" is trending is out of date. Look at this week's videos.
- **Reading lifetime totals as momentum.** Billions of hashtag views say nothing about this week.
- **Using a hit song on a business account.** It can be muted or removed and creates a rights problem. Use cleared sounds or original audio.
- **Copying without a twist.** A straight copy adds nothing and reads as a brand trying too hard.
- **Arriving late.** If the team needs a week of approvals, ride formats, not sounds.
- **Every post a trend.** A feed of trend rides has no identity. Keep them a minority.

## Related skills

- `outlier-content-research`: the videos that beat a creator's own average, and why.
- `short-video`: produce a short video from an idea that doesn't need a person on camera.
- `instagram-content`: adapt the same idea for Reels.
- `influencer-discovery`: find creators who can run a trend for you.
- `creator-brief`: brief a creator on a trend ride without killing their style.
- `industry-trend-report`: slower topics rising across search, news and forums.
