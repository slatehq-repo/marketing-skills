---
name: webinar-to-content
description: "Turns one webinar recording into three weeks of content without losing what made it useful: a cleaned, timestamped transcript, an inventory of the strongest moments (answers to real audience questions, numbers, stories, objections), then the assets in order of value: the on-demand page, recap emails for attendees and no-shows, a recap article, 3–6 clips with timestamps and captions, a post for each speaker, a newsletter section, FAQ entries from the Q&A and a sales note on the objections raised, with approvals and a publishing schedule. Use when someone asks to repurpose a webinar, turn a webinar recording or transcript into blog posts, social posts or emails, write the webinar recap, pick clips from a webinar, or get more out of a webinar after it ran."
license: MIT
compatibility: "Any AI agent. Needs the transcript (pasted, or read from a public URL); the chat, Q&A and poll exports from the webinar platform make it much better. Video editing happens in the team's own tools."
metadata:
  title: "Webinar to content"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Research, Knowledge Base, Short video, Images and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/webinar-to-content"
  author: "Slate"
  version: "1.0.0"
---

# Webinar to content

Turns one webinar into a set of assets that each carry one idea from the session: the on-demand page, recap emails, a recap article, short clips, speaker posts, a newsletter section, FAQ entries and a sales note. It starts from what the audience reacted to (their questions, poll answers and chat) rather than from the slide order, keeps quotes and numbers exactly as said, and gets speaker approval before anything goes out. A generic repurposing prompt pastes the transcript into a blog post; this produces fewer, better pieces with timestamps, sources and a schedule. In [Slate](https://slatehq.com) it also reads your Brand Kit, so every piece is written in your voice with your CTAs.

## When to use

- "Repurpose our webinar", "turn the webinar into blog posts", "write the webinar recap", "what clips should we cut", "social posts from the webinar", "write the on-demand page", "we have the recording, now what".
- Any recorded talk with an audience: webinars, panels, live streams, virtual summit sessions, customer training.
- Not for planning the webinar or its first follow-up emails: use `webinar-plan`.
- Not for a talk or video without audience questions or polls: use `video-to-content`.
- Not for repurposing an article or report: use `content-repurposing`.

## What you need

Required:
- **The transcript** with timestamps and speaker names. If you only have the recording, get a transcript from the webinar platform or a transcription tool first.
- **The webinar's goal and next step** (demo, trial, assessment), so every asset points somewhere.

Ask for, or assume and state:
- **Chat, Q&A and poll exports.** They show which moments mattered to the audience. Without them, judge from the transcript and say so.
- **Slides**, for charts and frameworks worth turning into images.
- **Speakers and permissions**: who is external, and what they agreed to (recording, clips, quotes). Default: external speakers approve every quote and clip.
- **Channels the brand actually runs**: blog, newsletter, LinkedIn, X, YouTube, help centre. Produce only for those.
- **Attendance segments**, if the webinar follow-up hasn't been sent yet, so the recap emails fit `webinar-plan`'s segments.

## Data and tools

- **In Slate:** Brand Kit gives voice, audience and CTAs. Research (app only) pulls the transcript when the recording is on YouTube. Knowledge Base (app only) keeps the transcript, slides and Q&A so later articles and sales answers can draw on them. Short video (app only) turns a clip script into a short video, and Images (app only) makes quote cards and slide-based images in the brand's style. Artifacts holds the content plan and drafts.
- **With the Slate MCP server:** `get_brand_context` for voice and CTAs; `web_research` with `action: "scrape"` (`url`, `extract_mode: "markdown"`) when the transcript or replay page is at a public URL; `create_artifact` (`title`, `content_text`) for the plan and each draft. Research, Knowledge Base, Short video and Images aren't available through MCP yet: use the Slate app.
- **Without Slate:** paste the transcript, the chat and Q&A exports and the voice guide; cut clips in the video editor the team uses.

## Procedure

1. **Clean the transcript.** Label speakers, remove filler words and false starts, fix product names and terms, and mark anything inaudible as `[unclear]`. Never change meaning. Keep the timestamps.
2. **Inventory the moments.** Go through the transcript and the exports and log every candidate moment: timestamp, speaker, type (answer to an audience question, number, story, framework, objection, quotable line, demo), whether it stands alone without the slides, the audience signal (how many asked, poll result, chat reaction) and whether it needs approval. A 45-minute webinar usually yields 15–30 moments.
3. **Pick the spine.** Choose the 3–5 ideas the audience reacted to most that also lead to the webinar's next step. Drop moments that only make sense with a slide, mention unreleased features, name a customer without permission, or contain a number nobody can source.
4. **Choose the asset set** for the channels the brand runs, in this order, using the specs in `references/asset-specs.md`:
   - Within 48 hours: the on-demand page (replay, summary, chapters with timestamps, next step) and the recap emails, one for attendees and one for no-shows.
   - Week 1: the recap article, organised by the spine ideas, not by the agenda, with the best quotes, one or two embedded clips and an "audience questions" section; one post per speaker in their own voice.
   - Weeks 1–3: 3–6 clips of 30–90 seconds, one idea each, hook in the first sentence, captions on; a newsletter section; quote cards or a carousel from the strongest slide.
   - Evergreen: FAQ entries from the Q&A (question as asked, a direct 40–60 word answer, then detail) and a sales note listing each objection raised with the best answer given.
   Any answer strong enough for its own page goes to `seo-article-writer` as a separate article; check search demand first.
5. **Write each asset.** One idea per asset, a hook taken from the moment itself, a link back to the replay and the next step. Quote people verbatim apart from removing filler, with name and title. Check every number against the speaker's source; if none exists, cut the number or ask.
6. **Protect people.** Attendees are never named in public content; a question can be paraphrased ("one attendee asked how …"). Customers mentioned on air are anonymised unless they agree in writing. External speakers approve their quotes, clips and posts before publishing; give them a deadline and send the post drafts so they can publish from their own accounts.
7. **Schedule it.** Build a three-week calendar: recap emails and on-demand page first, the article in week 1, two or three clips a week, the newsletter on its usual day. While an attendee offer is open, assets point to it; after the deadline, switch to the evergreen next step.
8. **Measure** after three weeks: on-demand registrations and replay views, clip views and click-throughs, article sessions, replies to the recap emails, meetings booked from replay viewers. Note which idea performed best: it is the next webinar's topic.

## Output

```markdown
## Webinar to content: <webinar title>, recorded <date>
Goal and next step: <…>. Channels: <…>. Sources: transcript, <chat/Q&A/polls>.

### Moment inventory
| # | Timestamp | Speaker | Type | Stands alone | Audience signal | Approval needed |

### Spine (3–5 ideas)
1. <idea>: moments #, #, #

### Asset plan
| Asset | Channel | Idea | Moments used | Owner | Approval | Publish date |

### Clip list
| Clip | Start–end | Hook line | Caption text | Platform |

### Drafts
<on-demand page, recap emails, article, posts, FAQ, sales note>

### Approvals outstanding
<who, what, by when>
```

## Quality checks

- Every quote matches the transcript word for word apart from removed filler, and names the speaker.
- Every number has a source the speaker can point to; numbers without one are cut.
- No attendee is named; customers are named only with written permission.
- Each clip has a start and end timestamp and makes sense with the sound off (captions) and without the slides.
- Each asset carries one idea and one next step, and links to the replay.
- Assets exist only for channels the brand actually runs.
- External speakers have approved, or the item is marked as waiting for approval.

## Common mistakes

- **Publishing the transcript as the article.** Spoken order isn't reading order. Organise by the 3–5 ideas and cut the rest.
- **Clips that start with context.** "So, as I was saying" loses viewers in two seconds. Start on the claim or the question.
- **Ignoring the Q&A.** Audience questions are the best signal of what the market wants and the best FAQ and article material.
- **One idea spread across ten posts.** Each asset needs its own point; repeating the same takeaway ten times teaches followers to scroll past.
- **Skipping speaker approval.** A misquoted guest won't come back, and a clip they didn't approve can end a partnership.
- **Everything in week one.** Spread clips and posts over three weeks so the webinar keeps bringing replay viewers.

## Related skills

- `webinar-plan`: the webinar itself and its first follow-up emails.
- `content-repurposing`: the same method for articles, reports and other written sources.
- `video-to-content`: talks and videos without an audience Q&A.
- `seo-article-writer`: a full article from one strong answer.
- `linkedin-post-writer`: polish the speaker posts.
- `short-video`: turn a clip script into a finished short video.
