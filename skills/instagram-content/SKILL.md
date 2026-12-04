---
name: instagram-content
description: "Plans and writes Instagram content for a brand or creator account: 3-4 content pillars, a mix of Reels, carousels, single images and stories, captions with the hook before the 'more' cut, Reel concepts with a first-three-seconds hook, shot list and on-screen text, and a grid plan that keeps the profile coherent across the next 9-12 posts, built on the account's own past results when they're pasted. Use when someone asks for Instagram captions, Reels ideas or scripts, an Instagram content plan or calendar, a grid or feed plan, story ideas, or what to post on Instagram."
license: MIT
compatibility: "Any AI agent. Instagram blocks plain web fetches, so past posts and insights are pasted or exported from the account. Producing the images and video needs a design tool, a video editor or an image model."
metadata:
  title: "Instagram content"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_sheet, edit_sheet_rows, create_artifact (Slate MCP); Brand Kit, Images, Short video and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/instagram-content"
  author: "Slate"
  version: "1.0.0"
---

# Instagram content

Plans two to four weeks of Instagram and writes it: pillars that suit the account, a format mix that uses Reels to reach new people, carousels for saves and stories for existing followers, captions whose first line earns the tap, Reel concepts built around the first three seconds, and a grid plan so the profile reads as one account rather than a pile of posts. A generic prompt returns thirty caption ideas with thirty hashtags each. This skill starts from what the account's own insights say works, writes only what the team can actually shoot, and says plainly when it is planning without data. In [Slate](https://slatehq.com) it also reads your Brand Kit for voice and products, and the Slate app can make on-brand images and short videos.

## When to use

- "Plan our Instagram for next month", "write captions for these photos", "Reels ideas for our product", "script a Reel", "plan our grid", "story ideas for launch week", "what should we post on Instagram".
- Brand accounts (B2C and B2B) and creator accounts.
- Not for carousel slide copy in depth: use `carousel-writer`. Not for LinkedIn: use `linkedin-post-writer`.
- Not for briefing outside creators: use `creator-brief`.
- Not for producing the video itself: use `short-video`.

## What you need

Required:
- **The account**: who it is, what it sells or stands for, who follows it.
- **The period and capacity**: how many weeks, and what the team can produce each week (photos, on-camera people, product shots, design templates, editing time).

Ask for, or assume and state:
- **Goal**: new followers, saves and shares, traffic to the link in bio, sales, community. Default: saves and shares from the right audience.
- **Past performance**: the last 20-30 posts with reach, saves, shares, follows and plays, exported or screenshotted from the account's insights. Without it, the plan is a first test and says so.
- **Voice**: 3-5 captions the team considers on-brand.
- **Visual identity**: colours, fonts, photo style, existing Reel cover style.
- **Key dates**: launches, drops, events, seasonal moments.
- **Link in bio** destination and any offer.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, voice and CTAs. Images (app only) makes on-brand images and carousel visuals. Short video (app only) turns a script into a short video. Sheets holds the plan, one row per post.
- **With the Slate MCP server:** `get_brand_context` for audience, products and CTA; `create_sheet` with `name` and `columns`, then `edit_sheet_rows` with `mode: "add"` and `rows` keyed by the returned column IDs, for the plan; `create_artifact` (`title`, `content_text`) for captions and Reel scripts. Images and Short video aren't available through MCP yet. Slate doesn't read Instagram: paste or export the account's insights.
- **Without Slate:** insights exported from the account's professional dashboard, a spreadsheet for the plan, and the team's design and video tools.

## Procedure

1. **Read the account first.** With pasted insights, rank the last 20-30 posts by saves plus shares per reach, and separately by follows gained. For the top five and bottom five, note format, pillar, hook type and caption length. Write three findings in the form "<format or pillar>: <n> saves and shares per 1,000 reach, against <n> for <other>", each traceable to the numbers. Without insights, state that the plan is a test and what you will measure.
2. **Set 3-4 pillars.** For example: **teach** (how-to, tips the audience saves), **show** (behind the scenes, product in use, process), **prove** (customer results, reviews and user posts shared with permission), **people** (team, community, founder). Offer posts: at most one in five for creators and B2B accounts; shops can sell more often if each post still teaches or entertains.
3. **Set the format mix from capacity.** Reels to reach people who don't follow yet; carousels for depth and saves (slide copy via `carousel-writer`); single images for announcements, strong photos and quotes; stories for followers. A sustainable default: 3-4 feed posts a week, stories on most days. One good Reel a week beats five rushed ones. Use collab posts when a partner, customer or creator co-owns the content; they show on both profiles.
4. **Write the captions.** The first line carries the hook, because only about 125 characters show before "more". Then short paragraphs, then one CTA: save, send to a specific person ("send this to whoever runs your store's inventory"), a specific question, or the link in bio. Name the topic plainly, since Instagram search reads caption words. Hashtags: 3-5 specific ones, never generic tags. Write alt text for every image. Captions stay under Instagram's 2,200-character limit, and Reel captions are usually short.
5. **Write the Reel concepts.** For each: the idea in one line; the hook for the first three seconds, both visual (movement, a face, the result first) and on-screen text of about eight words or fewer; the beats (hook, value, payoff, CTA); a shot list with what the team can actually film; on-screen captions, since many people watch without sound; a cover frame that reads on the grid; audio (original voiceover, or music chosen in the app; business accounts have a restricted music library, so check what's licensed). Keep each Reel as short as the idea allows. Script template and hook types: `references/reels-and-captions.md`.
6. **Plan stories as a rhythm, not a script.** Each week: reshare every new feed post, one poll or question sticker, behind the scenes, one link sticker to the current offer. Keep evergreen stories in Highlights (about, proof, FAQ, offer).
7. **Plan the grid.** Map the next 9-12 posts in rows of three. The newest post appears top left, so plan from the bottom up. No two neighbours with the same format, pillar or dominant colour. The grid shows a portrait crop, not the full post, so keep cover text centred and check the crop before posting. Give Reel covers one consistent title style. Choose up to three pinned posts, which take the first slots of the grid: who you are, your best proof, the current offer. Avoid puzzle grids where one post means nothing on its own.
8. **Fill the plan.** One row per post: date, format, pillar, idea, hook, caption, CTA, visual or shot list, audio, hashtags, alt text, owner, status.
9. **Set what to measure.** Per post: saves, shares, follows, reach from non-followers, profile visits, link clicks. Review at the end of the period by pillar and format, keep what earns saves, shares and follows, and change the rest.
10. **Hand over** the plan, the grid map, the captions and the Reel scripts.

## Output

```markdown
## Instagram plan: <account>, <dates>
Goal: <goal> · Cadence: <n> feed posts a week + stories · Data: <insights for posts from <date> to <date> / none, first test>

### What the account's numbers say
1. <finding, with the numbers behind it>

### Pillars and mix
| Pillar | Share | Formats |

### Plan
| Date | Format | Pillar | Idea | Hook | Caption | CTA | Visual / shot list | Audio | Hashtags | Alt text | Status |

### Grid (newest top left)
[12 Reel · teach]   [11 Carousel · prove]  [10 Image · offer]
[9 Carousel · teach] [8 Reel · show]       [7 Image · people]
…

### Reel scripts
<one block per Reel: hook, beats, shot list, on-screen text, cover, audio>

### Measure and review on <date>
```

## Quality checks

- Findings come from the account's own numbers, or the plan says it's a first test.
- Every post is something the team said it can produce.
- Each caption's hook works before "more"; one CTA; 3-5 specific hashtags; alt text written.
- Every Reel has a three-second hook (visual and text), a shot list, on-screen captions, a cover and licensed audio.
- The grid map has no two neighbours alike and pinned posts chosen.
- Offer posts stay within the agreed share; no engagement bait ("comment YES", "tag three friends"); no invented results, reviews or customer quotes.

## Common mistakes

- **Planning without reading the insights.** The account's own top posts are better evidence than any general advice.
- **Slow Reel openings.** A logo, a greeting or "so today…" loses the viewer before the point.
- **Thirty hashtags.** A few specific tags describe the post; a wall of generic ones adds nothing.
- **Sound-only Reels.** Without on-screen text, people watching on mute never get the point.
- **A grid made of one format.** Twelve product shots in a row read as a catalogue.
- **Reposting customer content without asking.** Get permission and credit the creator.

## Related skills

- `carousel-writer`: slide-by-slide copy for the carousels in the plan.
- `short-video`: produce the Reels in Slate.
- `on-brand-images`: images in the brand's style.
- `creator-brief`: brief creators and customers for collab posts.
- `content-repurposing`: turn a blog post or webinar into Instagram posts.
