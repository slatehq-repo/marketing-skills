---
name: youtube-seo
description: "Packages a YouTube video to be found in search and clicked in browse: a target search phrase checked against what YouTube suggests and what already ranks, 3–5 title options with the click-deciding words first, thumbnail text that adds to the title instead of repeating it, a description whose first 150 characters carry the hook and the phrase, chapters that meet YouTube's rules, a few tags and hashtags, a pinned comment and an end-screen plan. Use when someone asks for YouTube SEO, video titles, a YouTube description, chapters or timestamps, tags, thumbnail text, keywords for a video or channel, or why a video isn't found in YouTube search."
license: MIT
compatibility: "Any AI agent. Web search or a browser helps to read YouTube's search suggestions and results. The channel's YouTube Studio data (search terms, impressions, click-through rate) is optional and comes from the user; no public tool gives exact YouTube search volume."
metadata:
  title: "YouTube SEO"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, create_artifact (Slate MCP); Research (YouTube search and transcripts), Semrush, Brand Kit and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/youtube-seo"
  author: "Slate"
  version: "1.0.0"
---

# YouTube SEO

Writes everything a video needs around it to be found and chosen: the search phrase, the title, the thumbnail text, the description, chapters, tags, hashtags, a pinned comment and the end screen. It starts from what the video actually delivers, decides whether the video should win in search or in the home feed, and checks the phrase against what YouTube suggests and what already ranks before writing a word. Generic attempts stuff keywords into tags and repeat the title on the thumbnail; this skill puts the phrase where it counts and makes the title and thumbnail split the job. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and voice.

## When to use

- "Write the title and description for this video", "YouTube SEO for this upload", "add chapters", "what tags should I use", "thumbnail text ideas", "keywords for our YouTube channel", "why doesn't our video show up in YouTube search".
- Before uploading a video, or when an older video gets impressions but few clicks (using the user's own analytics).
- Not for writing the video itself: use `youtube-video-script`.
- Not for designing the thumbnail image: brief it here, then use `on-brand-images` or a designer.
- Not for keywords for web pages: use `keyword-research`.
- Not for video schema on the page where the video is embedded: use `schema-markup-generator`.

## What you need

Required:
- **What the video delivers**: the transcript, the script or a detailed outline. Metadata has to match the content, so don't write it from a topic alone.
- **The viewer**: who the video is for and how much they already know.

Ask for, or assume and state:
- **Timestamps**: the final edit's times for chapters. Without them, write chapter labels and mark the times as "to fill from the edit".
- **Channel context**: the niche, typical video length, and whether the channel is small or established. Default: small channel, so favour specific phrases over broad ones.
- **Links**: the one main link (product, lead magnet, related article), plus anything mentioned in the video.
- **YouTube Studio data** for an existing video: impressions, click-through rate by traffic source, YouTube search terms. Use only what the user gives.
- **Language and country**: default to the channel's main audience.

## Data and tools

- **In Slate:** Research (app only) searches YouTube for a phrase and returns the ranking videos with their titles, channels and view counts, plus transcripts, so you can see what already ranks and what it covers. Semrush gives Google volume and question keywords: a proxy for how-to and comparison demand, not YouTube volume. Brand Kit gives audience, voice and CTAs. Artifacts holds the package for review.
- **With the Slate MCP server:** `keyword_research` with `view: "related"` and `keyword_type: "questions"` for the ways people phrase the question on Google; `web_research` with `action: "google_search"` and the `query` to see whether Google shows video results for the phrase (a video block means the video can earn Google traffic too); `get_brand_context`; `create_artifact` for the package. YouTube search isn't available through MCP yet: use the Slate app or check by hand.
- **Without Slate:** type the seed into YouTube's search box and note the suggestions; search the phrase and read the top 10–20 results; ask the user for their YouTube search terms report from YouTube Studio. Label demand "high, medium, low" from evidence such as suggestion position and how many recent videos target it. Never invent a volume.

## Procedure

1. **Read what the video delivers.** From the transcript or outline, write the promise in one sentence and list the main sections with their times.
2. **Decide the surface.** Search-first: how-to, tutorial, "what is", comparison, review, troubleshooting; people type these. Browse-first: opinion, story, news, behind the scenes; people are shown these. Most B2B education is search-first. The surface decides how the title is built.
3. **Find the phrase.** Start from three to five seeds in the viewer's words. Collect YouTube's suggestions for each seed, for "how to <seed>", "<seed> for <audience>" and "<seed> vs". For each candidate, read the top results: how closely they answer the phrase, how old they are, and how big the channels are. Pick one primary phrase and two to four secondary ones. Prefer a specific phrase where the top results are old, off-topic or thin over a broad phrase owned by large channels.
4. **Write 3–5 titles.** Under 70 characters, with the words that decide the click in the first 40–50 (mobile cuts the rest). Search-first: the phrase near the start, then the benefit. Browse-first: the outcome or tension first, with a concrete noun, never pure mystery. One number if it's true. No capitals for emphasis, no claim the video doesn't pay off. Mark one as recommended and one as the backup to try if the user's analytics later show weak click-through.
5. **Write the thumbnail text.** Two or three concepts, each with four words or fewer, that add what the title doesn't say (the result, the stakes, the object) and never repeat it. Note the one focal subject and that it must read at phone thumbnail size. If the channel has YouTube's built-in thumbnail testing, plan up to three variants that differ in one big element.
6. **Write the description.** The first ~150 characters show in search and above "more": lead with the payoff or the question and work the primary phrase in naturally; no greeting. Then two to four short paragraphs on what the video covers and who it's for, with the secondary phrases in sentences, and the main link early. Then chapters, labelled links, and three to five hashtags at the end. Stay well under YouTube's 5,000-character limit.
7. **Write the chapters.** The first starts at 0:00; at least three; each at least 10 seconds long; in order. Labels say what the viewer gets ("Set up the tracking script"), using searchers' words where they fit. Times come from the final edit, never estimated.
8. **Add tags and hashtags.** Five to ten tags: the exact primary phrase, its common misspellings and close variants. YouTube says tags play a minimal role in discovery, so keep them short. Three to five hashtags; YouTube ignores all hashtags on a video that has more than 60.
9. **Plan the rest.** A pinned comment that asks a question viewers will want to answer, or gives the resource link. The end screen (last 5–20 seconds): one video that continues the viewer's question, plus subscribe. The playlist it belongs in. A corrected caption file, because automatic captions mangle product and people's names.
10. **Set the review.** Tell the user what to look at in YouTube Studio after one to two weeks and again at 28 days: impressions and click-through rate by traffic source, YouTube search terms, and average view duration. Change the title or thumbnail based on those numbers, not on a guess.

## Output

```markdown
## YouTube package: <working title>
Promise: <one sentence>. Surface: <search-first / browse-first>.
Primary phrase: <phrase> (evidence: <suggestion rank, results checked, date>). Secondary: <list>.

### Titles
| # | Title | Chars | Built for | Notes |
| A (recommended) | | | Search | phrase at char 1 |
| B (backup) | | | Browse | |

### Thumbnail text
| Concept | Text (≤4 words) | Focal subject | What it adds to the title |

### Description (paste-ready)
<first 150 characters marked with |>
<body> · <chapters> · <links> · <hashtags>

### Tags
<comma-separated, under 500 characters>

### Pinned comment · End screen · Playlist
### Review after publishing
<what to check in YouTube Studio, and when>
```

## Quality checks

- The primary phrase came from YouTube's suggestions or real results, with the date checked; no volume number was invented.
- Every title is under 70 characters and promises only what the video delivers.
- Thumbnail text and title don't share words.
- The first 150 characters of the description read well on their own and contain the primary phrase.
- Chapters start at 0:00, number at least three, run at least 10 seconds each and use times from the final edit.
- Tags are under 500 characters in total; three to five hashtags.
- No view, click-through or retention numbers for the user's own videos appear unless the user supplied them; competitors' public view counts carry the date they were read.

## Common mistakes

- **Writing metadata from the topic, not the video.** Viewers who click and don't find the promise leave fast, and the video loses reach.
- **A broad phrase on a small channel.** "Email marketing" belongs to large channels; "email marketing for a two-person SaaS team" is winnable.
- **Title and thumbnail saying the same thing.** Split the job: the title names the topic or outcome, the thumbnail shows the stakes or the result.
- **Tag walls.** Tags carry little weight; a long list adds nothing.
- **Guessed chapter times.** Wrong times break YouTube's chapters and annoy viewers. Use the edit.
- **Judging a title after one day.** Wait for enough impressions in the user's analytics before changing it.

## Related skills

- `youtube-video-script`: write the video before packaging it.
- `on-brand-images`: make the thumbnail from the brief.
- `video-to-content`: turn the published video into an article and posts.
- `schema-markup-generator`: VideoObject markup for the page that embeds the video.
- `headline-generator`: more title angles when the shortlist feels flat.
- `outlier-content-research`: which videos in the niche beat their channel's average, and their titles.
