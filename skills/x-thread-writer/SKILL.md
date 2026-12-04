---
name: x-thread-writer
description: "Writes X (Twitter) threads and single posts with a clear payoff: first decides whether the idea needs a thread, a single post or one long post, then writes an opener that hooks and says what the reader will get, one beat per post with each post readable on its own, and a close that delivers the payoff with one ask, in the author's own voice from their real X posts. Use when someone asks for an X thread, a Twitter thread, a tweetstorm, tweets or X posts, to turn an article, talk, launch or build log into a thread, or to tighten a thread draft."
license: MIT
compatibility: "Any AI agent. Works from the author's notes and 5-10 of their real X posts, pasted. Web fetch helps to read a source article; X blocks plain fetches, so posts and analytics are pasted."
metadata:
  title: "X thread writer"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Research and Images in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/x-thread-writer"
  author: "Slate"
  version: "1.0.0"
---

# X thread writer

Turns one idea into an X thread or post that earns the read. It first decides whether the idea needs a thread at all (most don't), then writes an opener that stops the scroll and says what the reader gets, builds one beat per post so any post still makes sense when it's quoted alone, and lands the payoff with a single ask. Generated threads are usually a blog post chopped at 280 characters, padded to ten posts and closed with "follow me for more". This skill cuts every post that doesn't move the payoff forward and uses only facts the author supplied. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write an X thread on…", "turn this article into a thread", "tweetstorm about our launch", "a few tweets for this talk", "build-in-public thread", "tighten my thread", "write a tweet about…".
- Personal accounts (founders, engineers, marketers) and brand accounts.
- Not for LinkedIn: use `linkedin-post-writer`. Not for slides: use `carousel-writer`.
- Not for spreading one long piece across every channel: use `content-repurposing`.
- Not for a founder's overall channel plan: use `founder-brand-strategy`.

## What you need

Required:
- **The idea or source**: notes, an article, a talk transcript, launch notes, a result, an opinion.
- **The account** and **5-10 of its recent X posts**, pasted. X voice is usually shorter and looser than the same person on LinkedIn, so use X posts. Without them, write plainly and label the draft "voice not matched".

Ask for, or assume and state:
- **Goal**: followers in a niche, traffic to one page, a launch, signups, credibility with a community. Default: followers who care about the topic.
- **Reader**: who should feel this was written for them. Default: the Brand Kit's audience.
- **Post length available**: assume 280 characters a post unless the author confirms their account can post longer.
- **Assets**: screenshots, charts, a demo clip, a link.

## Data and tools

- **In Slate:** Brand Kit gives product facts, audience and CTAs. Web research reads a source article. Research (app only) pulls a YouTube transcript when the source is a talk or video. Images (app only) makes an on-brand image or chart card for the opener.
- **With the Slate MCP server:** `get_brand_context` for audience, products and CTA; `web_research` with `action: "scrape"` and the `url` to read the source; `create_artifact` (`title`, `content_text`) to save the draft. YouTube transcripts and Images aren't available through MCP yet: use the Slate app. Neither Slate nor plain web fetch reads X: paste posts and their numbers.
- **Without Slate:** paste the source and the posts; get transcripts from the video platform.

## Procedure

1. **Build a voice card from the X posts.** Typical length, casing (some authors write in lower case), punctuation, whether they number threads, emoji use, how they handle links, words they repeat, what they never do.
2. **State the payoff in one sentence.** "By the last post the reader will know / have / be able to …". If you can't write it, the idea isn't ready: ask the author what the reader should walk away with.
3. **Pick the shape.** Use the decision rules below. Say which shape you chose and why in one line.
4. **Write three openers on different angles.** Each one hooks (a specific result, a scene, a claim, a number) and promises the payoff ("the checklist we use", "what we changed, in 6 posts"). Keep it well under the limit, around 200 characters, so it still reads when quoted. It must work as a standalone post, because the opener is what gets reposted. A thread marker ("1/" or "(thread)") is optional and never the hook. No yes/no question, no "you won't believe". Recommend one.
5. **Map the spine before writing posts.** List the beats, one per post, front-loaded: the strongest beat goes in post 2 or 3, because fewer people read each post further down. Typical length: 4-10 posts. Patterns for list, how-to, story, breakdown, build log, launch and argument threads: `references/thread-patterns.md`.
6. **Write each post.** One beat. The point in the first line. Under the length limit with room to spare. Readable alone: repeat the noun instead of "this" or "it" pointing back to the previous post. Pull forward sometimes ("The fix was smaller than we thought."), not on every post. Numbers carry their source. Add an image only when it is proof (a screenshot, a chart), with alt text. No hashtags unless the author uses one.
7. **Close with the payoff and one ask.** The last post restates what the reader now has, in one or two lines, then makes one ask: follow for a specific topic, a reply to a specific question, the link, or a repost of the opener. Not two. The product, if mentioned at all, appears once.
8. **Place links last.** Keep outside links out of the opener. Posts with outside links have tended to get less distribution on X, so put the link in the final post or a reply, and check on your own account.
9. **Run the three tests.** **Cut test**: remove each post in turn; if the thread still works without it, delete it. **Standalone test**: read post 4 alone; it must make sense. **Payoff test**: does the last post deliver what the opener promised? Then count characters per post and sweep for AI tells (stock phrases, forced triplets, "here's the thing", em dashes the author never uses).
10. **Hand over** with posting notes: publish the whole thread at once, reply to early replies in the first hour, pin it if it's a cornerstone, and never delete and repost for reach.

## Decision rules

| The idea is | Shape |
|---|---|
| One observation, opinion or result | A single post. Most ideas are this. |
| 3-12 steps, items or beats that build on each other | A thread |
| An argument that needs paragraphs, and the account can post long | One long post; its first 280 characters (the visible preview) do the opener's job |
| A piece you want people to click through to | One post with the core insight in full, the link in a reply |
| A story with a turn | A thread of 5-8 posts, or one post if the turn fits in 280 characters |
| Several unrelated ideas | Separate posts on separate days, never one thread |

## Examples

Illustrative: a fictional developer-tools founder; the numbers are round, invented examples.

Weak opener:

```
A thread on what I've learned about onboarding developers. Let's dive in.
```

Strong opener:

```
We rewrote our docs' first page and the share of new users who make an API call on day one went from about a third to over half.

Here are the four changes.
```

Why: a specific result before a vague topic, a promise with a scope, and nothing the body can't deliver. A full example thread: `references/thread-patterns.md`.

## Output

```markdown
SHAPE: <single post / thread of n posts / long post>, because <reason>
PAYOFF: <one sentence>
VOICE CARD: <length> · <casing and punctuation> · <numbering> · never: <habits>

OPENERS
1. <opener> | angle: <result / scene / claim / number>
2. …
3. …
Recommended: <n>, because <reason>.

THREAD
1/ <text> (<n> chars)
2/ <text> (<n> chars) [image: <what it shows>, alt text: <text>]
…
n/ <payoff and one ask> (<n> chars)

REPLY (optional): <link with one line of context>
POSTING NOTES: <timing from the author's own numbers if pasted, pin or not, replies>
GAPS TO FILL: <list, or "none">
```

## Quality checks

- The shape was chosen on purpose; a thread exists only because the idea has several beats.
- The opener works alone, states the payoff and has a concrete result, scene, claim or number.
- Every post is under the confirmed character limit and makes sense read alone.
- Every post survived the cut test; the best beat is in post 2 or 3.
- The last post pays off the opener and makes exactly one ask, never bait ("like if you agree", "reply YES"); links sit in the last post or a reply.
- Every number, name and quote came from the author or the source; gaps are marked, not filled.
- The voice card came from real X posts, or the draft says "voice not matched".

## Common mistakes

- **Chopping an article.** Paragraph breaks aren't beats. Rebuild the idea as a sequence, one point per post.
- **Padding to ten posts.** Length isn't value. A tight five beats a loose twelve.
- **A teaser opener.** "I learned a lot this year (thread)" promises nothing. Say what the reader gets.
- **Posts that lean on the last one.** "This is why it matters" means nothing when quoted alone.
- **A cliffhanger on every post.** It reads as a trick by post three. Pull forward only where there's a real turn.
- **Two asks at the end.** Follow, subscribe, reply and buy compete. Pick one.

## Related skills

- `linkedin-post-writer`: the same idea for LinkedIn, in a longer single post.
- `carousel-writer`: when the beats need visuals.
- `content-repurposing`: plan one source across every channel.
- `founder-brand-strategy`: where X fits in a founder's channel mix.
- `humanizer`: a deeper sweep for AI tells.
