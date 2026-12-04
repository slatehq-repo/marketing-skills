---
name: reddit-aeo-playbook
description: "Finds the Reddit threads that ChatGPT, Perplexity, Google AI Overviews and other AI engines cite for your buyer prompts, reads what they say about you and your competitors, and plans honest participation: which threads to answer, which communities to join, reply drafts a moderator would leave up, and how to measure the effect on AI answers. Use when someone asks which Reddit threads AI cites, how to show up on Reddit for AI search, Reddit for AEO or GEO, or what to do about a Reddit thread that hurts the brand in AI answers. Needs live AI answers with citations and Reddit thread data: Slate (slatehq.com) includes both."
license: MIT
compatibility: "Needs AI answers with their citations and Reddit thread content. In Slate: AI answers and citations through the app or the MCP server; Reddit search and threads in the Slate app only. Otherwise each AI engine's API and the Reddit API, or threads pasted by hand."
metadata:
  title: "Reddit AEO playbook"
  category: "AI visibility (AEO/GEO)"
  requires: "data"
  data-needed: "Answers from ChatGPT, Perplexity, Gemini… (their APIs); Reddit data (API)"
  slate-tools: "query_citations, list_topics_prompts, web_research (Slate MCP); AI Tracker, Live AI search and Reddit research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/reddit-aeo-playbook"
  author: "Slate"
  version: "1.0.0"
---

# Reddit AEO playbook

AI engines quote Reddit because it reads like unbiased peer advice, so a handful of threads can shape what ChatGPT or Google's AI tells buyers about a category. This skill finds those exact threads for your prompts, reads how each one treats you and your competitors, sorts them into answer, correct, protect or learn, and plans participation that survives moderators: real people, disclosed, answering the question first. It never posts for you, never fakes accounts or votes, and it sets a baseline so you can see whether AI answers change.

> **Needs live data.** Live AI answers with the Reddit threads they cite, and the threads' contents, don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`); Reddit search and thread reading run in the Slate app only. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, use each AI engine's API for answers and citations, and the Reddit API or threads pasted by hand.

## When to use

- "Which Reddit threads does ChatGPT cite for our category?", "how do we show up on Reddit for AI search?", "Reddit strategy for AEO", "a Reddit thread trashes us and AI keeps quoting it".
- When AI visibility reports show reddit.com among the most-cited domains for your prompts.
- Not for mining Reddit for pain points and customer language: use `reddit-pain-points`.
- Not for drafting one reply to a thread you already chose: use `reddit-reply-drafter`.
- Not for all third-party sources AI cites (review sites, listicles, media): use `ai-citation-gap-finder`.

## What you need

Required:
- **Prompts**: the tracked prompts, or 20–50 buyer questions in the category. If none, build them with `ai-question-research` first.
- **Brand, product and honest weaknesses**: replies that hide weaknesses get downvoted.
- **Who will post**: named people with real Reddit accounts (founders, product managers, support engineers). Without them, the plan stops at monitoring and owned content.

Ask for, or assume and state:
- **Competitors** to watch in threads (default: the Brand Kit list).
- **Engines and country**: default all engines your data covers, in the main market.

## Data and tools

- **In Slate:** AI Tracker citations show the Reddit thread URLs that AI answers cite for your tracked prompts, how often, on which engines, and the answer excerpts around each citation. Live AI search runs prompts you don't track. Reddit research (app only) searches Reddit and reads threads with their comments. Web research reads Google results.
- **With the Slate MCP server:** `query_citations` with `view: "domain_urls"` and `domain: "reddit.com"` (cited threads with counts; filter with `platforms`, `dateRange`, `topicId`), then `view: "responses"` with a thread's `urlHash` for the answers that cite it; `list_topics_prompts` with `view: "prompts"` for the prompt list; `web_research` with `action: "llm_search"` (`query`, `platforms`) for untracked prompts, and `action: "google_search"` for "<question> reddit". Reddit search and thread reading aren't available through MCP yet: read threads in the app or paste them.
- **Without Slate:** each engine's API with citations, or the engines' own interfaces for a few prompts; the Reddit API under its terms, or threads pasted by hand. Reddit often blocks automated page fetches.

## Procedure

1. **Collect the cited threads.** From tracked citations: every reddit.com URL with its citation count, engines and the prompts behind it, last 90 days. For untracked prompts: run each on the engines and keep reddit.com citations. Add threads in Google's top 10 for "<question> reddit": Google's AI features draw on those results. Deduplicate by thread ID.
2. **Read each thread.** Record subreddit, title, age, whether it is archived or locked, score and comment count, the original poster's question, and how the brand appears: absent, recommended, criticised, or stated wrongly (quote it). Do the same for each competitor. Note the reasons commenters give.
3. **Sort every thread.**
   - **Answer**: cited, open, you're absent, and your product fits the question.
   - **Correct**: cited, open, and you're described wrongly or unfairly. Reply with facts and a fix, not a defence.
   - **Protect**: cited and positive about you. Don't post; note what the commenters valued.
   - **Learn**: cited but archived or locked, or not a fit. Use its questions and objections for owned content and the facts page.
   Reddit archives most posts after six months, so many cited threads can't take new replies.
4. **Map the communities.** List subreddits that appear across several prompts. For each: rules on self-promotion, links, flair, account age and karma, and whether vendors may take part. Record anything that rules you out.
5. **Score the open threads.** Citation weight (prompts × engines citing it: 3 for five or more, 2 for two to four, 1 for one) + fit (3 = your product solves the exact question, 1 = partial) + recency of last comment (2 under 30 days, 1 under 180). Work on threads scoring 5 or more first.
6. **Plan the participation.** For each named person: subreddits, a weekly cadence, and the ratio of helpful comments with no product mention to comments that mention it (at least 9 to 1). Add longer plays where rules allow: a moderator-approved AMA, an official account that answers support questions, and fixes to the product or docs when threads keep raising the same complaint.
7. **Draft replies for "answer" and "correct" threads**, for the named person to adapt and post themselves:
   - answer the question in the first sentence, using the poster's details;
   - 4–8 sentences, plain language, no feature lists;
   - name one or two real alternatives with honest trade-offs;
   - disclose the connection in one short clause ("I work on Example Co");
   - no links unless the subreddit allows them and the poster asked.
8. **Set the baseline and the re-check.** For each target prompt record today's Reddit citations, the specific threads, and whether AI answers mention you. Re-check monthly: citations, mentions, and whether your comments are still up. Expect months, not weeks.

## Output

```markdown
## Reddit in AI answers: <brand>, <date>
Prompts: <n> (<tracked/untracked>). Engines: <list>. Reddit share of all citations: <x%> (<source, window>).

### Cited threads
| Thread | Subreddit | Cited by (prompts × engines) | Open? | You | Competitors | Group | Score |

### Communities
| Subreddit | Prompts it appears for | Vendor rules | Who joins | Cadence |

### Reply drafts (for a person to post)
**<thread>**: <why this thread> · <draft>

### Owned-content follow-ups
| Question or objection from threads | Page to update or create |

### Baseline and re-check
| Prompt | Reddit threads cited now | Brand mentioned now | Re-check date |
```

## Quality checks

- Every thread is tied to the prompts and engines that cite it, with a date range.
- Brand and competitor mentions are quoted, not paraphrased into something stronger.
- Every draft discloses the connection and follows the subreddit's rules as recorded.
- Nothing is posted, voted on or messaged by the agent.
- Archived and locked threads are never in the reply list.
- The baseline is recorded before anyone posts.

## Common mistakes

- **Starting new promotional threads.** They get removed and rarely get cited. The cited threads already exist; work there and in the communities behind them.
- **Fake or undisclosed accounts.** Reddit and moderators ban them, and the ban becomes its own thread. Real people, disclosed.
- **Defending instead of fixing.** A combative reply to a complaint gets quoted too. Acknowledge, give facts, say what changed.
- **Links in every reply.** They trip spam filters; the brand name is enough.
- **Ignoring archived threads.** You can't reply, but they show the objections to answer on your own pages.
- **Expecting quick wins.** Engines re-read threads on their own schedule; measure monthly against the baseline.

## Related skills

- `ai-question-research`: the buyer questions to check for Reddit citations.
- `reddit-reply-drafter`: polish one reply for a chosen thread.
- `reddit-pain-points`: mine Reddit for objections and language.
- `ai-citation-gap-finder`: every third-party source AI cites where you're absent.
- `community-engagement-plan`: a broader community presence plan.
