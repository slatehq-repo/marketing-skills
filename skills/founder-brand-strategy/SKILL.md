---
name: founder-brand-strategy
description: "Builds a founder's public presence plan: what they want to be known for and by whom, 3-4 themes they have earned the right to speak on, a point of view per theme, the one or two channels that fit their audience and their time (LinkedIn, X, a newsletter, podcasts, talks), a weekly cadence they can keep, formats per channel, a voice card from their own writing and speech, guardrails, and the signals to review each month. Use when someone asks for a founder brand, personal brand strategy, founder-led content or marketing, thought leadership for a CEO, how a founder should show up on LinkedIn or X, or an executive content plan."
license: MIT
compatibility: "Any AI agent. Works from a short interview and the founder's own posts, talks or writing, pasted. LinkedIn and X block plain web fetches, so posts and analytics are pasted or exported."
metadata:
  title: "Founder brand strategy"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, mind_grep, web_research, create_artifact (Slate MCP); Brand Kit, Calls, Knowledge Base, Research, Live AI search and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/founder-brand-strategy"
  author: "Slate"
  version: "1.0.0"
---

# Founder brand strategy

Builds the plan behind a founder's public presence: who should know them and for what, the 3-4 themes they have earned the right to speak on, a point of view for each, the one or two channels worth their time, a cadence they can keep in a real week, and a voice card taken from how they actually write and talk. Generic personal-brand advice says "post daily and be authentic" and produces a founder who sounds like every other founder for three weeks, then stops. This skill starts from what the founder has lived, decided and measured, fits the plan to their hours, keeps their voice separate from the company's, and judges progress by the conversations it starts. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste the company's positioning.

## When to use

- "Build my personal brand", "founder brand strategy", "founder-led marketing", "thought leadership plan for our CEO", "how should I show up on LinkedIn", "should our founder be on X", "what should I be known for".
- A founder starting out, restarting after a long gap, or posting a lot with nothing to show for it. Also for other executives.
- Not for writing individual posts: use `linkedin-post-writer` or `x-thread-writer`.
- Not for next month's post-by-post plan: use `linkedin-content-calendar`.
- Not for the company's voice: use `brand-voice`. Not for one-off contrarian theses: use `thought-leadership-angles`.

## What you need

Required:
- **The founder**: role, company, background, what they've built or done that few others have.
- **A 30-45 minute interview** (questions in `references/founder-interview.md`), or written answers.
- **Their own words**: 3-5 posts they wrote, or, if they don't post, a talk or podcast transcript, a memo, an email to customers. This sets the voice card.

Ask for, or assume and state:
- **What the presence should do for the company in the next 12 months**: pipeline, hiring, fundraising, category leadership, partnerships. Default: pipeline.
- **Who must notice**: the buyer role, candidates, investors.
- **Time**: hours a week the founder will really give, and whether someone drafts for them.
- **Current presence**: profiles, follower counts, past posts with analytics if available, talks, podcasts, newsletter.
- **Off-limits topics**: fundraising numbers, named customers, politics, competitors.

## Data and tools

- **In Slate:** Brand Kit gives the company's positioning, audience, products and competitors. Calls (app only) shows the founder's own phrases in sales calls (often their best voice sample) and the questions buyers ask most. Knowledge Base (app only) holds decks, memos and talk transcripts. Research (app only) pulls transcripts of the founder's YouTube talks and podcast appearances. Live AI search shows whether ChatGPT, Perplexity, Gemini and others name the founder or company when asked about their topic, a baseline worth rechecking. Artifacts holds the strategy document.
- **With the Slate MCP server:** `get_brand_context` for positioning, audience and competitors; `mind_grep` with a `query` ("founder", "decision") for saved notes; `web_research` with `action: "scrape"` and the `url` for the founder's blog or published articles, and `action: "llm_search"` with a `query` like "who are the experts on <topic>" for the AI baseline; `create_artifact` (`title`, `content_text`) for the strategy. Calls, Knowledge Base and Research aren't available through MCP yet. Neither Slate nor plain web fetch reads LinkedIn or X: paste posts and analytics.
- **Without Slate:** the interview, pasted posts and transcripts, analytics exported from LinkedIn or X, and the AI engines asked by hand.

## Procedure

1. **Set the job.** One primary outcome for 12 months and at most one secondary. Name the people who must notice, by role. Write the "known for" sentence: "<Founder> is the person <audience> goes to for <specific thing>, because <what they've done>." If the "because" is thin, the themes must be narrower.
2. **Audit the starting point.** From pasted posts and analytics: what they post about, how often, what earned comments from the target audience (not likes from peers), and when they stopped and why. List talks, podcasts and articles. Note what the founder enjoys: writing, talking, teaching on camera. Optionally run the AI baseline: ask the AI engines who they'd recommend on the topic and record whether the founder or company appears.
3. **Inventory the right to speak.** From the interview: experiences, decisions, mistakes, numbers the company owns, customer patterns, beliefs they hold that peers don't. Each item gets a line and a permission status.
4. **Choose 3-4 themes.** A theme passes four tests: the founder has done it (experience), holds a view on it that someone could disagree with (point of view), the buyer cares about it (relevance), and the inventory holds at least six months of material (supply). For each theme write the point of view in one sentence and five seed posts from real material. Drop any theme that fails one test.
5. **Write the voice card.** From their writing and, better, their speech: sentence length, openings, favourite words and images, humour, how they disagree, what they never say. Founder voice and company voice differ: the card governs personal posts. Add a never-say list (jargon, corporate phrases, claims they can't back).
6. **Pick channels.** One primary, at most one secondary for the first 90 days, using the decision rules below. Everything else is a repurposing target, not a commitment.
7. **Set the cadence from their week.** Write a weekly routine with times: for example, two LinkedIn posts, 15 minutes of comments on most weekdays, one podcast guest slot a month. If someone drafts, set the loop: a fortnightly 20-minute interview, drafts in the founder's voice, the founder edits and approves every post. Nothing goes out that the founder wouldn't say in a room.
8. **Set formats per channel and the reuse loop.** One deeper piece a month (a newsletter issue, a talk, a long post) feeds the short posts. Name which formats suit the founder: text, document carousels, short video, live audio.
9. **Write the guardrails.** Topics that need sign-off, who checks numbers, how to handle a post that goes wrong, customer names only with permission, no engagement pods or automation.
10. **Set the signals and the review.** Monthly: inbound conversations that mention the founder's content, comments and follows from target-role profiles, invitations (podcasts, talks), candidates citing posts. At 90 days: keep, change or drop each theme and channel. Rerun the AI baseline if it was taken.

## Decision rules

| The audience mostly is | And the founder prefers | Primary channel |
|---|---|---|
| B2B buyers, any function | Writing | LinkedIn |
| Developers, technical buyers, startup and investor circles | Short, frequent writing | X |
| Any, with depth and patience | Long-form writing | A newsletter, with LinkedIn or X to distribute it |
| Any | Talking | Podcast guesting, with clips and posts made from each episode |
| Practitioners learning a craft | Teaching on camera | YouTube |
| A tight professional community | Conversation | That community (Slack, Discord, forums), plus one public channel |

When two rows fit, choose the one where the buyer already reads, then the one the founder will still do in month six.

## Output

```markdown
# Founder brand strategy: <name>, <role>, <company>
Job for the next 12 months: <primary> (secondary: <…>) · Who must notice: <roles>
Known for: "<sentence>"

## Starting point
What exists, what has worked (with numbers if supplied), AI baseline if taken.

## Themes
| Theme | Point of view | Right to speak | Five seed posts (from real material) |

## Voice card
Rhythm · openings · words and images · humour · how they disagree · never says

## Channels and cadence
| Channel | Role | Formats | Weekly routine | Who drafts | Approval |

## Reuse loop
<monthly deep piece> → <posts, clips, carousels>

## Guardrails
<topics needing sign-off, number checks, customer names, what to do if a post goes wrong>

## Signals and review
Monthly signals: <list> · 90-day review on <date>: keep / change / drop rules
```

## Quality checks

- The "known for" sentence names a specific audience and a specific thing, backed by something the founder has done.
- Every theme passes all four tests and has five seed posts from real material.
- The voice card came from the founder's own writing or speech, not the company's copy.
- One primary channel, at most one secondary, chosen by the decision rules.
- The weekly routine fits the hours the founder gave, with a named drafter and approver.
- Signals measure conversations and invitations, not only followers and likes.
- Nothing in the plan relies on invented stories, numbers or customer names.

## Common mistakes

- **Themes the founder hasn't lived.** "The future of AI" is everyone's theme. "What we learned putting AI in front of 200 support agents" is theirs.
- **Every channel at once.** Five half-run channels lose to one done well for a year.
- **Company voice on a personal profile.** People follow a person. Brand copy under a founder's name reads as a press release.
- **A ghostwriter without the founder's material.** Drafts made from nothing sound like nothing. The interview is the input.
- **Judging by followers.** A small audience of the right buyers beats a large one of peers.
- **Stopping at week three.** Plan the cadence the founder can keep in a bad week.

## Related skills

- `linkedin-post-writer` and `x-thread-writer`: write the posts in the founder's voice.
- `linkedin-content-calendar`: turn the themes into next month's posts.
- `story-bank`: keep the founder's stories sourced and ready.
- `thought-leadership-angles`: sharpen a theme's point of view into publishable theses.
- `podcast-guest-pitching`: get the founder onto the right shows.
- `newsletter-writer`: run the founder's newsletter.
