---
name: youtube-video-script
description: "Writes a YouTube script that keeps the title's promise: a hook in the first 30 seconds with no greeting, a structure chosen for the video type (tutorial, explainer, list, case study, opinion, comparison), segments that each set up, build and pay off one point, a change of pace every few minutes, what's on screen beside every spoken line, and an ending that sends viewers to the next video. Use when someone asks to script a YouTube video, write the talking points or outline for a video, plan a tutorial, explainer, product demo or opinion video, or rewrite an opening where viewers drop off."
license: MIT
compatibility: "Any AI agent. Web search helps to check facts. The channel's retention data from YouTube Studio helps to fix an existing video and comes from the user; the script never estimates views or retention."
metadata:
  title: "YouTube video script"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Research (YouTube search and transcripts), Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/youtube-video-script"
  author: "Slate"
  version: "1.0.0"
---

# YouTube video script

Writes a script a presenter can read and an editor can cut: the spoken words in one column, what's on screen in the next, timed against the target length. The title and thumbnail make a promise; the first 30 seconds confirm it, every segment pays off one part of it, and the ending hands the viewer to the next video instead of telling them it's over. Generic scripts open with a greeting, explain before they show, and save the best part for the end; this one shows the result early and gives the viewer something they can use before the two-minute mark. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and voice.

## When to use

- "Script a YouTube video on …", "write the talking points for this video", "outline a tutorial", "a product demo video", "turn this idea into a 10-minute video", "fix the intro, people leave in the first 30 seconds".
- A planned long-form video (3–20 minutes) for a brand or founder channel, a webinar recut as a YouTube video, a product walkthrough.
- Not for 15–60 second brand films or Shorts made from the site: use `short-video`.
- Not for titles, descriptions, chapters and tags: use `youtube-seo`.
- Not for turning an existing video into articles and posts: use `video-to-content`.
- Not for creator-style video ads: use `ugc-video-ad-scripts`.

## What you need

Required:
- **The topic and the promise**: the working title, or one sentence on what the viewer gets. If there's no title yet, write a working one first and refine it with `youtube-seo`.
- **The viewer**: who they are and what they already know (beginner, practitioner, expert).
- **The substance**: the key points, the proof (results, a demo, a story, data) and what can actually be shown on screen.

Ask for, or assume and state:
- **Target length**: default 8–10 minutes for a tutorial or explainer, 5–7 for an opinion piece.
- **Format**: talking head, screen recording, demo, interview, or a mix. Default: talking head with screen inserts.
- **The presenter's voice**: a past transcript or script. Default: plain, second person, conversational.
- **The next step**: the next video to send viewers to, and any lead magnet or product mention. Default: one related video, no hard sell.
- **Retention data** for an existing video, if this is a rewrite. Use only what the user pastes from YouTube Studio.

## Data and tools

- **In Slate:** Brand Kit gives audience, voice, products and CTAs. Research (app only) searches YouTube for the topic and pulls transcripts of the top videos, so the script covers what they miss instead of repeating them. Web research checks facts and reads sources. Artifacts holds the script for review.
- **With the Slate MCP server:** `get_brand_context` for audience and voice; `web_research` with `action: "google_search"` and a `query` to check facts, or `action: "scrape"` with a `url` to read a source; `create_artifact` (`title`, `content_text`) for the script. YouTube search and transcripts aren't available through MCP yet: use the Slate app, or paste them.
- **Without Slate:** paste the transcripts of two or three competing videos (YouTube's transcript panel) for the gap check, and the retention graph points from YouTube Studio for a rewrite. Never estimate views, click-through or retention.

## Procedure

1. **Lock the promise.** Write the title's promise in one sentence ("By the end, you'll be able to …" or "You'll know whether …"). Under it, list what the video can show for each part. If part of the promise can't be shown or proven, change the promise now, not in the edit.
2. **Check what already exists (optional, recommended).** Read the transcripts of the two or three videos that rank for the topic. Note what they all say (cover it briefly), what they get wrong or skip (your angle), and how long they take to reach the point (yours should be faster).
3. **Pick the structure** for the video type from `references/structures-and-hooks.md`: tutorial, explainer, list, case study or story, opinion, comparison or review. Each has its own order; a comparison, for example, gives the verdict up front because search viewers came for it.
4. **Write the hook (0:00–0:30).** Line one restates the promise in different words from the title, or shows the result. Line two raises the stakes or names the obstacle. Line three sets the contract ("by the end, you'll have …"). Show proof within the first 15 seconds: the finished result, the before and after, the number. No greeting, no channel intro, no "in this video", no subscribe request. A cold open is allowed only with a moment that is really in the video. Write two or three hook options.
5. **Outline the segments.** One segment per key point, usually 60–120 seconds. Each has a setup (the question it answers), tension (the wrong way, the complication, the attempt) and a payoff (the answer, shown). End each segment with a line that opens the next one. Deliver something usable before 2:00. Put a strong point second or third rather than saving all of it for the end.
6. **Plan the changes of pace.** A visual or format change about every 30–60 seconds in the first few minutes (a cut to the screen, a graphic, a new angle), then a re-engagement beat every 2–3 minutes: a demo, a reveal, a mistake, a short story, a new constraint. These are design choices, not predictions. When the user gives a retention graph, put the fixes at its drop points and say which drop each fix targets.
7. **Write the spoken script.** Second person, short sentences, one idea per sentence, words the presenter would say out loud. Read every line aloud in your head; rewrite anything that needs a breath in the middle. Beside each line, write what's on screen: A-roll, screen recording, B-roll, on-screen text, graphic, or a callout. Mark every claim that needs a source.
8. **Place the calls to action.** At most one mid-video mention of a resource or product, after the first payoff, framed as help for the viewer's next step. End on the next video: one that continues the viewer's question, with the exact line that sends them there, timed for the end screen (the last 5–20 seconds). Never close with "that's it for today": it tells the viewer to leave.
9. **Check the length.** Divide the word count by the presenter's pace (measure it from a past video; plan with 140–160 words a minute if there's nothing to measure). Cut to the target. Cut any segment the video can't show.

## Output

```markdown
## Script: "<working title>" (<n> min, <structure>)
Promise: <one sentence>. Viewer: <who>. Format: <talking head + screen>.
Words: <n> at <pace> wpm ≈ <runtime>.

### Hook options
A (recommended): <three lines>  ·  B: <…>  ·  C: <…>

### Script
| Time | Beat | Spoken | On screen |
|---|---|---|---|
| 0:00 | Hook: result | "…" | Finished dashboard, full screen |
| 0:20 | Hook: contract | "…" | Presenter, text: "3 steps" |
| 0:30 | Segment 1: setup | "…" | |
| … | Re-engagement: demo | | Screen recording |
| 9:40 | End: next video | "…" | End screen: <video> |

### B-roll and graphics list
### Claims to verify
- <claim> — <source or "needs source">
```

## Quality checks

- The title's promise is restated in the first two spoken lines, and proof appears in the first 15 seconds.
- No greeting, intro sting or subscribe request before the first payoff.
- Every segment ends with something the viewer didn't have at its start, and that payoff is visible on screen.
- Every spoken line has an "on screen" entry.
- Runtime from the word count is within 10% of the target.
- Every claim and number has a source or is marked "needs source"; nothing about views, retention or click-through is estimated.
- The ending names one next video and the line that sends viewers to it.

## Common mistakes

- **Explaining before showing.** Viewers leave while you set context. Show the result, then explain.
- **A hook that oversells.** A promise the video doesn't keep loses viewers at the first segment; keep the hook inside what you can show.
- **Saving the best for last.** Most viewers never reach it. Pay off something real early and keep one strong reveal for later.
- **Writing for reading.** Long sentences and parentheses trip presenters. Write for the ear.
- **No visual plan.** A script with only words becomes a static talking head. Plan the screen with the words.
- **Closing with a goodbye.** End on the next video, not on "thanks for watching".

## Related skills

- `youtube-seo`: titles, description, chapters and thumbnail text for the finished video.
- `short-video`: a 15–60 second film or Short from the same idea.
- `video-to-content`: an article, posts and clips from the published video.
- `outlier-content-research`: which videos in your niche beat their channel's average, and why.
- `fact-checker`: verify every claim in the script before recording.
- `humanizer`: strip stiff, generated-sounding phrasing from the spoken lines.
