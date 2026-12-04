---
name: influencer-discovery
description: "Finds and vets creators for a campaign on Instagram, TikTok, YouTube or LinkedIn: a long list from creators your audience already follows, competitors' partners, platform search and hashtags; a quick screen; then for each finalist the median views and engagement of recent posts (sponsored and organic apart), audience-fit evidence from comments, a fake-follower check, twelve months of brand-safety review and past sponsorships. Returns a ranked shortlist with numbers and verdicts, near misses, what to ask before contracting, and the disclosure every paid or gifted post needs. Use when someone asks to find influencers or creators, build an influencer list, vet creators, check an influencer for fake followers, pick YouTubers or LinkedIn creators for a sponsorship, or plan product seeding. Needs social platform data: connect a scraper or the platforms' APIs, or paste exports."
license: MIT
compatibility: "Needs creators' public profiles and recent posts with dates, views and engagement counts: a scraper, the platforms' APIs where allowed (the YouTube Data API is free with a key), an influencer database export, or posts captured by hand. Slate adds YouTube search and video details in the app, Brand Kit, web research and Sheets; Instagram, TikTok, X and LinkedIn data are not in Slate yet."
metadata:
  title: "Influencer discovery"
  category: "Social media and community"
  requires: "data"
  data-needed: "Social platform data (scraper or API)"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, execute_sheet (Slate MCP); Brand Kit, YouTube research, Web research and Sheets in the Slate app. Instagram, TikTok, X and LinkedIn data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/influencer-discovery"
  author: "Slate"
  version: "1.0.0"
---

# Influencer discovery

Builds a creator shortlist a brand can defend before it spends money. Candidates come from the strongest sources first (creators the audience already follows, creators who already talk about the category), every finalist is measured on the median of their recent posts against their own followers and against the other candidates, and the audience is judged from evidence in the comments, not from follower counts. Each creator gets a fake-follower check, a brand-safety review and a look at how their sponsored posts perform and whether they disclose them. A generic attempt ranks by followers and averages; this one shows the numbers, the date they were read, and why each name made the cut or didn't.

> **Needs live data.** Creators' recent posts with dates, views and engagement counts on Instagram, TikTok, YouTube and LinkedIn don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export. Public profiles can also be read by hand for a shortlist of 15–25 creators.

## When to use

- "Find influencers for our launch", "build a creator list", "who should we sponsor on YouTube?", "vet these creators", "does this influencer have fake followers?", "LinkedIn creators in our space", "product seeding list".
- Before a paid campaign, a seeding wave, an affiliate push or a sponsored series.
- Not for briefing creators once chosen: use `creator-brief`.
- Not for recruiting affiliates and partner sites at scale: use `affiliate-recruitment`.
- Not for judging one newsletter or podcast sponsorship: use `sponsorship-evaluator`.

## What you need

Required:
- **Goal**: awareness, content you can reuse in ads, sales through codes or links, or credibility with a professional audience. It decides what weighs most.
- **Audience**: who must see it, where they live, what language they speak.
- **Platforms**: default Instagram and TikTok for consumer brands, YouTube and LinkedIn for B2B.

Ask for, or assume and state:
- **Tier and budget**: nano (under 10k followers), micro (10k–100k), mid (100k–500k), macro (500k–1M), mega (over 1M). Default micro for seeding and sales, mid for awareness.
- **How many**: default a shortlist of 10, from 40–80 candidates.
- **Exclusions**: competitors' ambassadors, creators the brand has declined before, topics the brand avoids.
- **Regulated category** (health, finance, alcohol, children's products): stricter claim and audience rules apply.

## Data and tools

- **In Slate:** Instagram, TikTok, X and LinkedIn data aren't in Slate yet. Brand Kit gives the audience, positioning, competitors and approved claims. Research (app only) searches YouTube by topic and reads a video's details (views, date, channel) and transcript, so you can find YouTube creators and check what they actually said about products; it doesn't list a channel's uploads, so a channel's baseline comes from its videos page or the YouTube Data API. Web research runs Google searches for creators, roundups and "<competitor> sponsored" posts, and reads creators' sites and media kits. Sheets holds the shortlist and can tag niche and topic with an AI column.
- **With the Slate MCP server:** social platform data and YouTube research aren't available through MCP. `get_brand_context`; `web_research` with `action: "google_search"` and `action: "scrape"`; `import_csv_to_sheet` and `execute_sheet` for the candidate log.
- **Without Slate:** a scraper for each platform; the YouTube Data API (free key) for channel uploads with views, likes and comments; Instagram's Graph API can read another business or creator account's posts and counts from your own business account; TikTok's Research API is for approved researchers only; the platforms' own creator marketplaces, where you can access them as an advertiser; an influencer database export; or profiles read by hand. Follower history for the fake-follower check: Social Blade or the database's growth chart.

## Procedure

1. **Write the brief** in five lines: goal, audience, platforms, tier, number needed. Confirm anything you inferred.
2. **Build the long list**, strongest sources first, one line per creator with platform, handle, source and why they surfaced:
   - creators who already mention or tag the brand, or whom customers name when asked;
   - creators who posted about the category or problem in the last 90 days;
   - creators who did disclosed sponsorships for adjacent brands that aren't competitors;
   - competitors' partners, to know who is taken and who may be free later;
   - platform search and hashtags for niche phrases, sorted by recent; YouTube search for topic queries.
   Open each profile: the handle must match the name and niche the source claimed.
3. **Quick screen** on the public profile: posted in the last 14 days; at least half of the last 12 posts on topic; language and market match; inside the tier; not a minor; nothing obviously off-brand; not exclusive to a competitor. Keep 15–25 finalists.
4. **Measure each finalist** on the last 12–20 posts, leaving out pinned posts, giveaways and posts under seven days old. Split sponsored from organic. Record median views, median engagement rate (one formula per platform, in `references/vetting-and-disclosure.md`), view rate (median views ÷ followers), sponsored median ÷ organic median, posts per week, and mean ÷ median (above 3 means one hit carries the account). Medians, never averages.
5. **Read the audience.** Sample 50–100 comments across five posts. Count people describing themselves ("as a nurse…", "our team uses…"), purchase questions, and the languages used. Rate audience fit high, medium or low, and say what the rating rests on.
6. **Run the fake-follower check** in the reference: comment quality, growth spikes, views against followers, follower samples, engagement pods. Label the result "no signals", "some signals" or "likely inflated". These are signals, not proof.
7. **Review brand safety and conflicts**: twelve months of captions and a few transcripts; a Google search for the name plus "scam", "controversy" and "apology"; claims the brand could never make; competitor partnerships in the last six months; whether past sponsored posts were disclosed. A creator who hides sponsorships is a legal risk to you.
8. **Score and decide** with the weights in the reference. Brand safety and "likely inflated" are gates: a fail is out whatever the score. Verdicts: shortlist, hold (a number is missing), or out with the number that failed.
9. **Prepare the next step** for each shortlisted creator: what to ask before contracting (audience screenshots from their own analytics, dated within 30 days: top countries, ages, gender split; rate and what it includes; usage rights; exclusivity) and the disclosure terms to put in the contract and brief.

## Output

```markdown
## Creator shortlist: <campaign>, <platforms>, <market>
Read <date> from <scraper / API / export / by hand>. Long list <n> → finalists <n> → shortlist <n>.

### Shortlist
| Creator (link) | Platform | Followers | Median views | Engagement rate (formula) | View rate | Sponsored ÷ organic | Audience fit (evidence) | Authenticity | Safety | Score | Why |

### Near misses
| Creator | What failed (the number) | Recheck when |

### Ask before contracting
- <creator>: <questions>

### Disclosure every post needs
<platform tool + words in the post, per the reference>
```

Deliver the full candidate log (CSV or a sheet) with every number and post link.

## Quality checks

- Every number has a read date and comes from posts you can link; nothing is estimated from follower count.
- Medians over 12–20 posts, sponsored and organic apart, with fresh posts excluded.
- Every audience-fit rating names its evidence and a confidence level.
- Every finalist has an authenticity label and a brand-safety result; gate fails are out.
- No creator is described by guesses about age, ethnicity, gender or health.
- The disclosure section is present and specific to each platform used.

## Common mistakes

- **Ranking by followers.** Reach that doesn't match your audience is waste. Fit and median views lead.
- **Averages.** One viral post makes a small account look big. Use medians and check mean ÷ median.
- **Reading engagement rate alone.** Bought comments and pods inflate it. Read the comments themselves.
- **Ignoring sponsored performance.** Some creators' audiences tune out ads. Compare sponsored with organic.
- **Skipping disclosure.** The brand is responsible for its creators' disclosures. Put the rules in the contract and check every post.
- **Trusting media kits.** Ask for dated screenshots from the creator's own analytics.

## Related skills

- `creator-brief`: brief the chosen creators without killing their style.
- `affiliate-recruitment`: recruit creators and sites for a commission programme.
- `ugc-video-ad-scripts`: scripts for creators making content for your ads.
- `sponsorship-evaluator`: judge a newsletter or podcast sponsorship before paying.
- `tiktok-trend-research`: trends a creator could run for you.
- `outlier-content-research`: what a creator's best posts have in common.
