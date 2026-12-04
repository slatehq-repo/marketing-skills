---
name: video-to-content
description: "Turns a video's transcript into a content pack: an inventory of every usable moment with its timestamp, then only the pieces the video can carry, such as an article restructured for reading, LinkedIn and X posts with one idea each, a newsletter blurb, exact pull quotes, and a list of clips with start and end times, the opening line and why each one stands alone. Use when someone asks to repurpose a YouTube video, turn a video or talk into a blog post, write posts from a video, find clips in a long video, or get more out of a webinar recording or interview on YouTube. Needs the video's transcript: built into the Slate app (slatehq.com), or the YouTube Data API for your own videos, or a pasted transcript."
license: MIT
compatibility: "Needs the video's transcript with timestamps. YouTube transcripts are built into the Slate app (not the Slate MCP server yet); otherwise use the YouTube Data API for your own channel's captions, or a transcript the user pastes."
metadata:
  title: "Video to content"
  category: "Video, podcast and creative"
  requires: "data"
  data-needed: "YouTube transcripts (API)"
  slate-tools: "Research (YouTube search and transcripts), Brand Kit, Semrush, Artifacts and Publishing in the Slate app; get_brand_context, keyword_research, create_artifact (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/video-to-content"
  author: "Slate"
  version: "1.0.0"
---

# Video to content

Turns one video into the written and short-form pieces it can honestly support. It reads the full transcript, logs every usable moment with its timestamp (claims, stories, frameworks, numbers, quotable lines, demos), and only then decides what to make: an article if the video has a teachable spine, a post for each idea that stands alone, and clips that start on a hook and end on a complete thought. Generic repurposing summarises the video top to bottom and invents a quota of posts; this skill keeps the speaker's exact words and numbers, links every quote to its moment, and leaves out what the video doesn't support.

> **Needs live data.** A video's transcript doesn't come with your AI agent. [Slate](https://slatehq.com) includes YouTube search and transcripts in the Slate app; the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) adds Brand Kit, keyword data and publishing, but not transcripts yet. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, pull your own channel's captions through the YouTube Data API, or paste the transcript.

## When to use

- "Turn this YouTube video into a blog post", "repurpose this video", "write LinkedIn posts from this talk", "find the best clips in this interview", "what can we make from this webinar recording".
- After a long video goes live (a talk, a tutorial, an interview, a panel, a founder video), or for a back catalogue that never got written up.
- Not for written sources (articles, reports, newsletters): use `content-repurposing`.
- Not for audio podcast episodes that need show notes: use `podcast-show-notes`.
- Not for a webinar's full follow-up plan (recap email, slides, sales follow-up): use `webinar-to-content`.
- Not for titles, descriptions and chapters on YouTube itself: use `youtube-seo`.

## What you need

Required:
- **The video**: its URL, or the transcript with timestamps. Without timestamps, quotes and clips can't be linked to their moment; say so and continue with the written pieces only.
- **Ownership**: whether it's the user's own video. For someone else's video, you can summarise, quote briefly and link; you can't republish their content or cut their clips without permission.

Ask for, or assume and state:
- **Which outputs**: default is the inventory plus whatever the video supports (article, posts, clips, quotes).
- **Channels**: default LinkedIn and X for posts, the blog for the article, Shorts and Reels for clips.
- **Brand voice and CTA**: from Brand Kit or a voice guide. Default: plain and direct, linking back to the video.
- **Target keyword for the article**, if the article should rank. Default: check whether a search phrase fits; if none does, write it as a thought-leadership piece.
- **Speaker names and titles**, spelled correctly.

## Data and tools

- **In Slate:** Research (app only) searches YouTube and pulls a video's details and transcript; if captions are missing, it says so, and you fall back to the user's own transcript. Brand Kit gives voice, audience and CTAs. Semrush gives volume and question keywords for the article's target phrase. Artifacts holds the content pack; Publishing sends the article to the CMS as a draft.
- **With the Slate MCP server:** YouTube transcripts aren't available through MCP yet; paste the transcript or use the Slate app. `get_brand_context` for voice and CTAs; `keyword_research` with `view: "overview"` and the `keyword` to check a target phrase, or `view: "related"` with `keyword_type: "questions"` for the questions the article should answer; `create_artifact` (`title`, `content_text`) for the pack.
- **Without Slate:** for your own channel, download captions through the YouTube Data API (it needs the channel owner's authorisation); otherwise copy the transcript from YouTube's transcript panel or your recording tool's export. Check keyword demand with Semrush or Ahrefs if the article should rank.

## Procedure

1. **Get the transcript and the facts.** Title, speakers, date, URL, length, and the transcript with timestamps. If captions are disabled or missing, stop and ask for a transcript; never work from the description or the title alone.
2. **Clean it.** Fix names, product terms and numbers against the video's description, slides or the speaker's site; speech-to-text mangles them. Mark anything you can't confirm as `[unclear]`. Keep the original timestamps.
3. **Build the inventory.** One row per usable moment: timestamp, type (claim, story, framework or steps, number, quotable line, opinion, question answered, demo), a one-line summary, whether it stands alone without the rest of the video, and the evidence (shown on screen, said with a source, or said without one). Keep results, estimates, anecdotes and predictions apart: they get different wording later.
4. **Decide what the video supports.** No quotas. An article needs a spine: at least three connected points, or one complete framework, or a full story with a result. A post needs one moment that stands alone. A clip needs a complete thought of about 20–60 seconds that hooks in its first sentence. Write the list of pieces with the moments each one uses, and what you're leaving out and why.
5. **Write the article** (when supported). Lead with the answer or the result, not "in this video". Organise H2s by the argument's logic, not the video's running order. Add what reading needs and talking skips: definitions, numbered steps, a table, a short summary. Quote the speaker exactly, with a timestamped link (`?t=<seconds>`) to the moment. Embed the video. Anything you add beyond the video is labelled and sourced. If there's a target phrase, use it in the title, the intro and one H2, naturally.
6. **Write the posts.** One idea per post, opening on the moment's sharpest line or number, in the brand's voice, ending with the link to the video (or to the timestamp). For X, a single post or a short thread when the idea has steps. For the newsletter, two or three sentences and the link.
7. **List the clips.** For each: start and end time on whole sentences, length, the opening line (if it doesn't hook, suggest an on-screen caption that does), why it stands alone, the caption text, and a vertical-crop note (is the speaker centred; is screen content readable at phone size). Order by strength.
8. **Pull the quotes.** Three to six exact quotes for quote cards and pull quotes, each with speaker and timestamp. Never tidy a quote into words the speaker didn't say; trim with an ellipsis instead.
9. **Check and hand off** against Quality checks, then save the pack. The article goes to the CMS as a draft for review, never straight to publish.

## Output

```markdown
## Content pack: <video title> (<length>, <date>)
Source: <URL>. Speakers: <names, titles>. Own video: <yes/no>.

### Inventory
| Time | Type | Moment (one line) | Stands alone | Evidence |

### What this video supports
- Article: <yes/no, why>. Posts: <n>. Clips: <n>. Left out: <moments and why>.

### Article draft
<H1, intro with the answer, H2 sections, quotes with timestamp links, embed>

### Posts
1. LinkedIn — uses <time>: <post>
2. X — uses <time>: <post>

### Clips
| # | Start–end | Length | Opening line | Why it stands alone | Caption | Crop note |

### Quotes
- "<exact words>" — <speaker>, <time>
```

## Quality checks

- Every quote is word for word from the transcript, with speaker and timestamp.
- Every number matches what was said, and its source is named when the speaker gave one.
- Clips start and end on complete sentences; none depends on context outside the clip.
- The article adds structure, not claims: anything not in the video is labelled and sourced.
- Third-party videos are summarised and quoted briefly with a link, not republished.
- Every piece links back to the video or the exact moment.

## Common mistakes

- **Summarising in running order.** Talks wander; articles shouldn't. Rebuild the order around the argument.
- **A quota of posts.** Ten weak posts dilute two strong ones. Make what the moments support.
- **Clips that start mid-thought.** "So that's why…" needs the minute before it. Start where the idea starts.
- **Cleaning quotes into new words.** Tidy filler with an ellipsis; never rephrase inside quotation marks.
- **Trusting the auto-transcript.** Names, products and numbers are where it fails, and where readers notice.
- **Working from the title and description.** Without the transcript, you're writing fiction about the video.

## Related skills

- `content-repurposing`: the same job for written sources.
- `podcast-show-notes`: titles, notes, chapters and clips for an audio episode.
- `webinar-to-content`: a webinar's recap, follow-ups and posts.
- `youtube-seo`: the video's own title, description and chapters.
- `seo-article-writer`: when the article needs full keyword research and a brief behind it.
- `linkedin-post-writer`: when a post needs more work than a repurposed moment.
