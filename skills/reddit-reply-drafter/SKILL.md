---
name: reddit-reply-drafter
description: "Drafts a reply to a Reddit thread for a named person to post from their own account: reads the whole thread and the subreddit's rules, decides whether a vendor should reply at all, answers the poster's actual question first, adds one specific detail from real experience, names honest alternatives, discloses the affiliation in plain words, links only when the rules allow and the poster asked, and runs a pre-post check. Use when someone asks to reply to a Reddit thread, answer a Reddit question about our product or category, respond to a Reddit complaint or comparison, correct something wrong said about us on Reddit, or make a Reddit comment not sound like an ad."
license: MIT
compatibility: "Any AI agent. Needs the thread's text with its comments and the subreddit's rules: pasted by the user, read through the Reddit API under its terms, or fetched where Reddit allows it."
metadata:
  title: "Reddit reply drafter"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context (Slate MCP); Brand Kit and Reddit research in the Slate app"
  homepage: "https://slatehq.com/skills/reddit-reply-drafter"
  author: "Slate"
  version: "1.0.0"
---

# Reddit reply drafter

Writes a Reddit reply that a moderator would leave up and a reader would upvote: it answers the question the poster asked, in the thread's own register, with one detail only a practitioner would know, and it says plainly who the writer works for. Before drafting, it reads the subreddit's rules and decides whether a reply from someone at the company belongs there at all; sometimes the right answer is not to post. The person who posts is a real, named member of the team using their own account. In [Slate](https://slatehq.com) it also reads your Brand Kit and the thread itself, so you don't have to paste your product facts or the comments.

## When to use

- "Reply to this Reddit thread", "someone asked about tools like ours on Reddit", "answer this question in r/…", "a Redditor is complaining about us", "this thread says something wrong about our pricing", "make this comment sound less like an ad".
- When `social-listening-digest` or `reddit-aeo-playbook` flags a thread.
- Not for planning ongoing participation across communities: use `community-engagement-plan`.
- Not for finding which threads AI engines cite: use `reddit-aeo-playbook`.

## What you need

Required:
- **The thread**: URL, or the post and its comments pasted.
- **Who will post**: name, role and relationship to the product (employee, founder, agency, partner), and their account's history in that subreddit.

Ask for, or assume and state:
- **What the poster knows firsthand** about the question: a number, a mistake they made, a setup they run. The best replies come from it.
- **Product facts**: what it does, pricing, limits, honest weaknesses, main alternatives. Default to Brand Kit.
- **The subreddit's rules**, if the agent can't read them.

## Data and tools

- **In Slate:** Reddit research (app only) reads the thread and its comments from a URL. Brand Kit gives product facts, voice, competitors and approved claims.
- **With the Slate MCP server:** `get_brand_context` for the product facts. Reddit isn't available through MCP: paste the thread and the rules.
- **Without Slate:** the user pastes the thread and the subreddit's rules (sidebar, rules page, wiki, pinned posts), or the agent reads them through the Reddit API under its terms. Reddit often blocks plain page fetches.

## Procedure

The rules here exist for concrete reasons. Reddit's content policy bans spam, vote manipulation and fake accounts; moderators ban accounts, and Reddit can ban a domain across the whole site. A hidden affiliation found later ends the person's credibility in that community, and screenshots of brand astroturfing spread further than the comment ever did. In the US, the FTC requires anyone with a material connection to the product, employees included, to disclose it when they recommend it.

1. **Read the whole thread.** Write down the poster's question in one sentence, their constraints (budget, team size, tools, country), what the top answers already say, whether you or competitors are mentioned (quote it), the thread's age, and whether it's archived or locked.
2. **Read the subreddit's rules**: self-promotion, whether vendors may take part, links, required disclosure or flair, account age or karma minimums. Quote the lines that apply.
3. **Decide the reply type.**
   - **Don't reply** when the rules forbid vendors or self-promotion in comments; the thread is archived or locked; the question is already well answered and you'd add nothing new; the poster has no firsthand knowledge to add; or the thread is a pile-on about your company (escalate to whoever owns communications instead).
   - **Reply without the product** when the poster asked how to do something rather than which tool to use, or your product isn't honestly the best answer.
   - **Reply with the product** when the poster asked for tools or alternatives, or your product directly solves the stated problem.
   - **Complaint about you**: acknowledge what's true, give the fix or the next step, keep it public; ask for a direct message only if account details are needed, and say why.
   - **Wrong information about you**: one calm correction with a source (docs, changelog, pricing page).
   - **Comparison**: honest trade-offs, including when a competitor fits better.
4. **Draft the reply.**
   - The first sentence answers the question, using the poster's own details.
   - Add one specific thing from experience: a step, a number, a trap to avoid.
   - Match the thread: usually three to eight sentences in plain paragraphs. No headings, bold labels, bullet lists or emoji unless the top comments use them.
   - Disclose in the same comment, next to the first product mention: "I work at Example Co, so I'm biased." Never only in the profile.
   - For tool questions, name one or two alternatives with honest trade-offs.
   - No link unless the rules allow it and it answers the question; then a plain link to the specific page, never a shortener.
   - No calls to action ("DM me", "book a demo"), no superlatives, no claim the poster couldn't defend in the replies.
   - Write it for this thread only. The same text pasted into several threads is spam.
5. **Give the poster two versions** (the draft and a shorter one) and note where to add their own experience in their own words. The person posts; nobody posts on their behalf.
6. **Run the pre-post check.** Every line must pass: rules followed, disclosure present, question answered in the first sentence, every claim true and checkable, link allowed or absent, unique text, and the poster can answer follow-ups within a day. A draft that fails gets one rewrite; if it fails again, skip the thread.
7. **After posting**: reply to follow-up questions within a day; log the link; never vote from other accounts or ask colleagues to vote or comment; if moderators remove it, read the reason and don't repost.

## Examples

Illustrative thread: "What do you use to track customer feedback from Slack and email? Team of six, small budget."

Reply that gets removed: "Check out Example Co, the best all-in-one feedback platform. Free trial here: <link>"

Reply that survives: "At six people I'd start with one shared tag in your help desk and a 15-minute weekly review before buying anything; the review habit does most of the work. When that breaks, it's usually because Slack requests never get tagged, so check how a tool captures those before anything else. I work at Example Co, which does this, so I'm biased: it's worth it once you're past a few hundred requests a month. Below that, a form feeding a spreadsheet is fine, and if you only need email, a cheaper inbox tool covers it."

## Output

```markdown
## Reddit reply: r/<subreddit>, "<thread title>" (<thread date>)
Verdict: <reply with product / without product / don't reply / escalate>. Why: <one line>
Rules read <date>: "<quoted rule lines>"

### Draft
<reply>

### Shorter version
<reply>

### Make it yours
- <where the poster adds their own experience>

### Pre-post check
| Check | Pass / fix |
|---|---|
| Rules followed | |
| Disclosure next to first product mention | |
| First sentence answers the question | |
| Claims true and checkable | |
| Link allowed, or none | |
| Unique to this thread | |
| Poster available for follow-ups | |
```

## Quality checks

- The verdict cites the subreddit's own rule text.
- Any product mention sits next to a plain disclosure.
- The reply answers the question the poster asked, not the one the company wanted.
- Facts about the product match Brand Kit or a public page; nothing is invented.
- No link, unless the rules allow it and the poster asked for options.
- The reply reads like one person writing to another.

## Common mistakes

- **Pitching instead of answering.** The poster wants their problem solved. Solve it first.
- **Disclosure at the end in small print**, or only in the profile. Put it next to the mention.
- **Brand voice.** Marketing phrasing and tidy formatting get downvoted on sight.
- **Arguing with critics.** One factual reply, then let it go.
- **Reviving dead threads** with a product mention. Old threads get a reply only if it adds something new.
- **Help from colleagues.** Coordinated upvotes or "me too" comments are vote manipulation and get accounts banned.

## Related skills

- `community-engagement-plan`: which communities to take part in, and how often.
- `social-listening-digest`: find the threads worth replying to each week.
- `reddit-aeo-playbook`: Reddit threads AI engines cite, and which to answer first.
- `reddit-pain-points`: the problems and language behind the threads.
- `brand-voice`: the voice the poster adapts into their own words.
