---
name: linkedin-post-writer
description: "Writes LinkedIn posts for a founder, executive or company page: one idea, three hooks on different angles with the reason each works, a structure matched to the post type (story, lesson, contrarian take, data, how-to), mobile line breaks and length, and a 25-point score before handover, all in the author's own voice taken from 3-5 of their real posts. Use when someone asks for a LinkedIn post, a founder or thought-leadership post, a better hook, to turn notes, a call transcript or an article into a LinkedIn post, or to score and fix a LinkedIn draft."
license: MIT
compatibility: "Any AI agent. Works from the author's notes and 3-5 of their real posts, pasted. Web fetch helps to read a source article; LinkedIn blocks plain fetches, so posts and analytics are pasted."
metadata:
  title: "LinkedIn post writer"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, mind_grep, web_research, create_artifact (Slate MCP); Brand Kit, Brain, Web research, Calls and Images in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/linkedin-post-writer"
  author: "Slate"
  version: "1.0.0"
---

# LinkedIn post writer

Writes one LinkedIn post that the right reader expands, reads to the end and answers: built on one idea the author actually holds, opened by a hook chosen from three real angles, shaped by the structure that fits the material, and scored out of 25 before it's handed over. Generic prompts produce the same broetry, triplets and "Agree?" endings as everyone else. This skill writes from the author's 3-5 real posts, refuses engagement bait, and turns every missing fact into a marked gap instead of an invented story or number. In [Slate](https://slatehq.com) it also reads your Brand Kit for positioning, audience and CTAs, and the Slate app can make the post's image.

## When to use

- "Write a LinkedIn post about…", "turn these notes into a post", "make this call transcript a LinkedIn post", "founder post", "thought-leadership post", "give me a better hook", "score my LinkedIn draft", "this post reads like AI".
- Posts for a personal profile (founder, executive, employee) or a company page.
- Not for a month of posts: use `linkedin-content-calendar`.
- Not for X: use `x-thread-writer`. Not for slides: use `carousel-writer`.
- Not for deciding a founder's themes and channels: use `founder-brand-strategy`.
- Not for finding the stories in the first place: use `story-bank`.

## What you need

Required:
- **The raw material**: notes, a voice memo transcript, a call excerpt, an article, a number, a decision. Something that happened or something the author believes.
- **Who posts**: a named person (role, company) or the company page.
- **3-5 of the author's real posts**, pasted. If they have never posted, 2-3 things they wrote themselves (emails, Slack messages, a talk transcript). Without any, write in a plain default voice and label the draft "voice not matched". Never pass a ghostwritten post off as a voice sample without saying so.

Ask for, or assume and state:
- **Goal**: conversations with buyers, hiring, authority on a topic, a launch or event, community. Default: authority with the buyer.
- **Reader**: one role ("heads of RevOps at 50-500 person SaaS companies"). Default: the Brand Kit's ideal customer.
- **Facts and permissions**: the source of every number, and whether named customers or colleagues agreed to be named. Default: nobody is named.
- **Link or CTA**, if any. Default: none.

## Data and tools

- **In Slate:** Brand Kit gives the company's positioning, audience, products, competitors, author persona and CTA, so don't ask for them; the founder's personal voice still comes from their own posts. Brain holds positions and stories the team saved. Calls (app only) finds customer phrases, objections and moments in recorded calls, with a quote and a link to where it was said. Web research reads a source article. Images (app only) makes an on-brand image for the post.
- **With the Slate MCP server:** `get_brand_context` for brand, audience, products and writing style (author persona, CTA text and destination); `mind_grep` with a `query` ("customer story", "pricing decision") to find saved material; `web_research` with `action: "scrape"` and the `url` to read a source article or the author's blog; `create_artifact` (`title`, `content_text`) to save the draft for review. Calls and Images aren't available through MCP yet: use the Slate app. Neither Slate nor plain web fetch reads LinkedIn: paste posts and analytics.
- **Without Slate:** paste the posts, notes and source. A voice guide from `brand-voice` helps if one exists.

## Procedure

1. **Build a voice card from the real posts before drafting.** Note: typical length in characters; average sentence length; paragraph habit (one sentence per line, or 2-3 sentence paragraphs); how posts open (scene, number, claim); words and phrases they use often; what they never do (emoji, hashtags, exclamation marks, lists, questions at the end); how they end. Never reuse their sentences in the new post.
2. **Find the one idea.** Write it as one sentence a reader could repeat: "<claim>, because <reason or evidence>". If the material holds three ideas, pick the one with the best proof and list the others as future posts. If the author's position is missing, mark `[AUTHOR'S TAKE: …]` and ask; never write an opinion for them.
3. **Let the material pick the post type.** Something happened to the author: **story**. A mistake or decision and what changed: **lesson**. A common belief they disagree with, with evidence: **contrarian take**. A number they own: **data post**. Steps they actually use: **how-to**. No real event means no story; no number means no data post. Beat-by-beat structures: `references/hooks-and-structures.md`.
4. **Write three hooks on three different angles**, not three wordings of one. For each, name the pattern and say in one line why it works for this reader. Rules: the first line makes sense alone; the hook fits in roughly 140 characters, because LinkedIn shows only the first two or three lines on a phone before "see more"; it has a concrete noun or a number; it promises only what the body delivers. No question a reader can answer "no", no "I'm excited to announce", no throat-clearing ("I've been thinking a lot about…"). Ten patterns with their reasons: `references/hooks-and-structures.md`. Recommend one.
5. **Draft the body in the chosen structure.** One idea. Paragraphs of 1-3 sentences with a blank line between them. Mix sentence lengths; no more than two one-line paragraphs in a row unless the voice card says the author writes that way. Every number has its source and period ("across 40 onboarding calls this quarter"). Plain text only: LinkedIn doesn't render Markdown, and Unicode "bold" letters break screen readers and search.
6. **Set the length by type.** Starting ranges, then follow the author's habit: data or contrarian take 400-1,200 characters; story or lesson 500-1,800; how-to 1,000-2,200. The hard limit is 3,000 characters. A how-to with more than six steps, or a framework that needs a diagram, usually works better as a document carousel: say so and hand over to `carousel-writer`.
7. **Close with one ending.** Choose one: a specific question only the target reader can answer ("Heads of support: what's the first metric you check on Monday?"), a one-line takeaway, or one soft CTA. Never "Agree?", "Comment YES for the template", "Tag someone who needs this" or "Repost if…". Outside links go in the first comment or nowhere, since posts with links in the body usually reach fewer people (test it on your own account). Hashtags: 0-3 at the end, only if the author uses them. Tag people only if they are in the post and would be glad to be tagged.
8. **Mark every gap.** `[NUMBER: onboarding time before/after, from whom?]`, `[CUSTOMER NAME: needs permission]`, `[AUTHOR'S TAKE: …]`. A post with open gaps is not ready to publish, and you say so.
9. **Score and fix.** Score the draft on the 25-point rubric in `references/scoring-and-examples.md`: hook, one idea, proof, voice, close and format, 1-5 each. Fix anything scoring under 3. Then sweep for AI tells: stock phrases, "it's not X, it's Y", forced groups of three, em dashes the author never uses, a recap ending. Ship at 20 or more with nothing under 3.
10. **Hand over** in the output format, with the recommended hook in place and the alternatives listed.

## Examples

Illustrative: fictional founder of a scheduling tool for clinics; events and numbers are invented to show the method.

Before (a generic draft):

```
Customer feedback is more important than ever.

Here are 3 reasons every founder should talk to customers:
1. It builds trust
2. It drives innovation
3. It fuels growth

Agree? Let me know in the comments.
#startups #founders #customerfeedback #growth #leadership
```

After (lesson post, about 510 characters):

```
We lost our biggest clinic last spring.

They didn't move to a competitor. Our reminder texts went out at 6 a.m., patients complained to the front desk, and the front desk complained to the owner.

Nobody told us. The account had zero support tickets.

Since then I call two customers every Friday, and I pick the ones who never write to support.

Ten calls in, the pattern is plain: our quiet accounts had problems they'd stopped reporting.

Founders: when did you last speak to a customer who never complains?
```

Rubric score: before 7/25 (hook 1, one idea 2, proof 1, voice 2, close 1), after 22/25. What changed: a specific moment replaces a claim about "feedback"; one idea (quiet accounts churn silently) instead of three slogans; a specific detail (6 a.m. texts) does the persuading; the author's own habit is the takeaway; the question can only be answered by the target reader. More pairs (contrarian, data, how-to): `references/scoring-and-examples.md`.

## Output

```markdown
VOICE CARD (from <n> posts): <length habit> · <sentence rhythm> · <opening habit> · uses: <words> · never: <habits>
POST TYPE: <story / lesson / contrarian / data / how-to> · GOAL: <goal> · READER: <role>
ONE IDEA: <one sentence>

HOOKS
1. <hook> | pattern: <name> | why it works: <one line>
2. <hook> | pattern: <name> | why it works: <one line>
3. <hook> | pattern: <name> | why it works: <one line>
Recommended: <n>, because <reason>.

DRAFT (<n> characters)
<the post exactly as it should appear, line breaks included>

FIRST COMMENT (optional): <link and one line of context>
SCORE: <n>/25 (hook <n>, one idea <n>, proof <n>, voice <n>, close and format <n>)
GAPS TO FILL BEFORE POSTING: <list, or "none">
```

Deliver the draft in a plain code block so line breaks survive copying.

## Quality checks

- The voice card came from the author's real posts, or the draft is labelled "voice not matched".
- One idea, statable in one sentence; the hook works alone, fits in about 140 characters and is paid off by the body.
- Every number, name and quote comes from the material or the author; nothing invented; gaps are marked.
- No engagement bait, no link in the body, no more than 3 hashtags, no Markdown or Unicode bold.
- Under 3,000 characters, and the length fits the post type and the author's habit.
- Scored 20/25 or more with no criterion under 3, and the score is shown.

## Common mistakes

- **Writing a story that didn't happen.** A plausible anecdote is fiction under the author's name. No event, no story: pick another post type.
- **Three hooks that say the same thing.** Rewording isn't choice. Each hook should lead with a different fact, moment or claim from the material.
- **Broetry.** One sentence per line, every line, reads as a performance. Use 1-3 sentence paragraphs unless the author genuinely writes that way.
- **Ending on bait.** "Agree?" and keyword-gated giveaways buy cheap comments from the wrong people. Ask a question only the buyer can answer.
- **Brand voice for a personal post.** The company's tone isn't the founder's. The voice card wins for personal profiles.
- **Burying the payoff.** If the best line is in paragraph four, it's the hook.

## Related skills

- `linkedin-content-calendar`: plan the month this post belongs to.
- `founder-brand-strategy`: the founder's themes, channels and cadence.
- `story-bank`: find sourced stories before writing story and lesson posts.
- `carousel-writer`: when the idea needs slides.
- `x-thread-writer`: adapt the idea for X.
- `humanizer`: a deeper AI-tell sweep on any draft.
- `brand-voice`: document the company voice the page posts in.
