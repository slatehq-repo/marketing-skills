---
name: podcast-show-notes
description: "Turns one podcast episode's transcript into everything it needs to publish: 3–5 title options, the short description podcast apps show, a show notes page with a summary, key takeaways, chapter timestamps, every resource mentioned and the guest's bio, exact pull quotes, a list of 3–5 clips with start and end times and the opening line of each, and a share kit for the guest. Use when someone asks for show notes, episode titles, an episode description, podcast timestamps or chapters, podcast clips, an episode page or blog post, or social posts for a podcast episode."
license: MIT
compatibility: "Any AI agent. Needs the episode transcript, ideally with timestamps, from the recording, editing or hosting tool. Links for resources mentioned come from the user or a web search."
metadata:
  title: "Podcast show notes"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Research (YouTube transcripts), Web research, Artifacts and Publishing in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/podcast-show-notes"
  author: "Slate"
  version: "1.0.0"
---

# Podcast show notes

Turns an episode transcript into a publish-ready set: titles, the app description, the show notes page, chapters, resources, quotes, clips and a share kit for the guest. It reads the whole episode first, finds the one thing a listener gets from it, and builds every piece around that, with timestamps that match the final edit. Generic show notes are a bland summary and a list of topics; these lead with the payoff, link every resource that was mentioned, and give the guest something they'll actually post. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the show's voice and call to action are already there.

## When to use

- "Write show notes for this episode", "episode title ideas", "podcast description", "timestamps for this episode", "chapters", "find clips in this episode", "a blog post for the episode", "posts the guest can share".
- After the edit is locked and before the episode is scheduled.
- Not for planning a new show: use `podcast-launch-plan`.
- Not for a video interview on YouTube: use `video-to-content` for the article and clips and `youtube-seo` for the YouTube metadata.
- Not for pitching your founder as a guest on other shows: use `podcast-guest-pitching`.

## What you need

Required:
- **The transcript of the final edit**, with timestamps. If the timestamps come from the raw recording, ask for the offset (the intro, the cold open and ad breaks shift every time after them).
- **Show basics**: show name, host, the guest's name and title spelled correctly.

Ask for, or assume and state:
- **Links**: the guest's site and social profiles, and anything mentioned (books, tools, companies, earlier episodes). Unknown links are marked `[link needed]`, never guessed.
- **Show conventions**: past show notes to match. Default: the structure in Output.
- **One call to action**: the show's or the brand's. Default: subscribe, plus the brand's main CTA from Brand Kit.
- **Search phrase for the episode page**, if the page should rank. Default: one phrase that matches the episode's main topic, used naturally.
- **Sponsors or paid relationships** that need a disclosure.

## Data and tools

- **In Slate:** Brand Kit gives the show's voice, audience and CTAs. Research (app only) pulls the transcript when the episode is also on YouTube. Web research finds the official link for each resource mentioned. Artifacts holds the notes for review; Publishing sends the episode page to the CMS as a draft.
- **With the Slate MCP server:** `get_brand_context` for voice and CTAs; `web_research` with `action: "google_search"` and the resource name as `query` to find its official page; `create_artifact` (`title`, `content_text`) for the notes. YouTube transcripts aren't available through MCP yet.
- **Without Slate:** export the transcript from the recording, editing or hosting tool; find links with a web search, then confirm each one with the user.

## Procedure

1. **Check the inputs.** Confirm the transcript matches the final edit and fix the timestamp offset. Correct the spelling of the guest, companies, products and people mentioned; transcription mangles names, and the text is what search engines and AI answers quote.
2. **Find the episode's promise.** In one sentence: what a listener knows or can do after this episode that they couldn't before. Then mark the 3–5 moments that carry it, each with a timestamp.
3. **List every resource mentioned**: books, tools, companies, people, articles, earlier episodes, with the timestamp where each comes up. Find the official link for each; mark unknown ones `[link needed]`.
4. **Write 3–5 titles.** Lead with the payoff or the guest's sharpest idea, not "Episode 47 with Jane Doe". Use the guest's name in the title when the audience knows it. Keep it short enough to survive truncation in podcast apps (about 60 characters is a safe target) and put the episode number in the app's own episode field, not the title. Mark one as recommended.
5. **Write the app description.** Apps show only the first line or two before cutting off, so the first 150–200 characters carry the hook: the problem or the promise, and who the guest is. Then two or three sentences on what's covered, the link to the full show notes, and any sponsor disclosure.
6. **Write the chapters.** One at every real topic change, starting at 0:00; usually 5–12 for a 30–60 minute episode. Labels say the idea ("Why the first sales hire should be a generalist"), not "Discussion" or "Topic 2". If the episode also goes to YouTube, the same chapters work there (first at 0:00, at least three, each at least 10 seconds).
7. **Write the show notes page.** A summary of three or four sentences; 3–5 key takeaways, each a specific claim with its timestamp; the chapters; resources with links; two or three exact pull quotes; about the guest (two or three lines, with links); one call to action; subscribe links. For a page that should rank, use the search phrase in the page title and once in the summary, link related episodes, embed the player, and add the cleaned transcript or a link to it.
8. **List the clips.** 3–5 clips of about 30–90 seconds, each a complete thought that hooks in its first sentence: start and end times on whole sentences, the opening line, the caption, and why it works without context. Order by strength.
9. **Make the guest share kit.** Two short posts the guest can copy (one about the idea, one about the conversation), the best clip with its caption, a pull quote for a quote card, and the episode link. Guests share more when the work is done for them.
10. **Run the quality checks** and hand over.

## Output

```markdown
## <Show name>: episode <n>, <guest>
Promise: <one sentence>. Final-edit offset applied: <+0:45 / none>.

### Title options
1. <title> (recommended) · 2. <…> · 3. <…>

### App description
<first 150–200 characters: the hook> <2–3 sentences> <link to notes> <disclosure>

### Show notes page
# <Title>
<summary, 3–4 sentences>
## Key takeaways
- <specific claim> (<mm:ss>)
## Chapters
00:00 <label>
## Resources mentioned
- <name>: <URL or [link needed]>
## Quotes
> "<exact words>" — <speaker>
## About <guest>
## <one CTA> · Subscribe: <links>

### Clips
| # | Start–end | Length | Opening line | Caption | Why it stands alone |

### Guest share kit
<two posts, the clip, the quote, the link>
```

## Quality checks

- Every timestamp matches the final edit, not the raw recording.
- Names of the guest, companies and products are spelled correctly throughout.
- Every quote is word for word from the transcript.
- Every resource has a confirmed official link or is marked `[link needed]`; no URL was guessed.
- The first 150–200 characters of the description work on their own.
- Chapters start at 0:00 and their labels describe ideas.
- Sponsors and paid relationships are disclosed in the description and the notes.

## Common mistakes

- **Titles that only name the guest.** "Episode 47 with Jane Doe" tells a stranger nothing. Lead with what they'll learn.
- **Timestamps from the raw recording.** The intro and ads shift everything; listeners land in the wrong place.
- **Topic lists instead of takeaways.** "We discussed hiring" is not a takeaway; "Hire a generalist first, because…" is.
- **Guessed links.** A wrong link to a guest's company is worse than none. Confirm or mark it.
- **No guest share kit.** The guest's audience is the easiest one to reach, and they rarely write the post themselves.
- **Clips that need the previous minute** to make sense. Start where the idea starts.

## Related skills

- `podcast-launch-plan`: format, guests and promotion for a new show.
- `video-to-content`: an article, posts and clips when the episode is a video.
- `youtube-seo`: titles, descriptions and chapters for the YouTube version.
- `content-repurposing`: more posts, emails and threads from the episode's ideas.
- `newsletter-writer`: an issue built around the episode.
- `podcast-guest-pitching`: getting your own people booked on other shows.
