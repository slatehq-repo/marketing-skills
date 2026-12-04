---
name: question-keyword-mining
description: "Collects the long-tail questions people ask about a topic from People Also Ask, related searches, autocomplete patterns, forums and Reddit, rewrites them as the searcher would type them, groups them by buying stage and question type, and assigns each one a home: a section, an FAQ answer or its own page. Use when someone asks for question keywords, People Also Ask research, FAQ ideas, what people ask about a topic, long-tail questions, or questions to answer in an article, help centre or product page."
license: MIT
compatibility: "Any AI agent. Web search makes it much better (People Also Ask, forum threads); without it, the user pastes results pages or threads. Keyword volume from a tool such as Semrush or Ahrefs is optional and only adds demand figures."
metadata:
  title: "Question keyword mining"
  category: "SEO: keywords and strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, keyword_research, get_brand_context (Slate MCP); Web research, Research (Reddit), Semrush and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/question-keyword-mining"
  author: "Slate"
  version: "1.0.0"
---

# Question keyword mining

Builds a question bank for a topic from the places people actually ask: People Also Ask boxes, related searches, forum and Reddit threads, and question-keyword lists. Each question is cleaned into the words a searcher would type, tagged with its buying stage and type, backed by evidence of demand, and assigned to the page that should answer it. A generic prompt invents plausible questions; this one records where each question was seen, so the list reflects real demand and real wording. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and products.

## When to use

- "Question keywords", "People Also Ask research", "what do people ask about …", "FAQ ideas for …", "long-tail questions", "questions to answer in this article", "help centre topics".
- Planning an article's sections, a product page FAQ, a help centre, or a cluster of short answer pages.
- Not for the questions buyers ask AI assistants, as prompts to track: use `ai-question-research`.
- Not for questions from your own Slack community, forum or YouTube comments: use `community-question-mining`.
- Not for pain points and language from Reddit threads: use `reddit-pain-points`.
- Not for a ranked keyword list with volume and difficulty: use `keyword-research`.
- Not for shaping one answer to win a featured snippet: use `featured-snippet-optimizer`.

## What you need

Required:
- **The topic** or 3–10 seed phrases.
- **Who the audience is and what you sell**, in a sentence, to keep only questions your buyers ask.

Ask for, or assume and state:
- **Market and language**: default to the country most customers are in.
- **Where answers will live**: blog, help centre, product page FAQ, or all three. Default: all three.
- **Existing pages**: a sitemap URL or a list, to check what is already answered.
- **How many**: default 40–80 questions after cleaning.

## Data and tools

- **In Slate:** Web research reads live Google results with People Also Ask and related searches, and reads forum and Q&A pages. Research searches Reddit and reads threads (app only). Semrush adds question keywords with volume. Brand Kit gives the audience, products and competitors.
- **With the Slate MCP server:** `web_research` with `action: "google_search"` (`query`, `locale`) returns organic results, People Also Ask and related searches; run it for each seed and again for the best questions to reach the next layer. Search `site:reddit.com <topic>`, `site:quora.com <topic>` or a niche forum the same way, then read threads with `action: "scrape"`. `keyword_research` with `view: "related"` and `keyword_type: "questions"` returns question keywords with volume (uses workspace credits). `get_brand_context` gives the audience. Reddit search as such is in the app only.
- **Without Slate:** your agent's web search and page fetch. Many search tools hide People Also Ask; when they do, ask the user to paste the boxes from a browser, and label questions built from autocomplete patterns or forum titles as such. A keyword tool's questions report adds volume if the user has one.

## Procedure

1. **Set up the query patterns.** For each seed, prepare: what is, how to, why, can I, does, is it, should I, which, when to; "[topic] vs", "[topic] for [audience]", "[topic] cost", "[topic] not working", "[topic] examples". These are search patterns, not questions to keep.
2. **Harvest People Also Ask.** Search each seed and record every People Also Ask question and related search. Then search the 3–5 most relevant questions themselves to reveal the next layer. Stop at two layers; deeper layers drift off topic.
3. **Mine forums and Reddit.** Search Reddit, Quora, Stack Exchange and the category's own communities for the topic. Read the 5–10 most active recent threads per seed. Record the question as asked, the wording people use, and the signal (replies, upvotes, date). Skip threads older than about three years unless the topic is stable.
4. **Add question keywords with volume** if a keyword tool is available: pull question ideas per seed and keep those with any measured volume.
5. **Clean and merge.** Rewrite each item as the plain question a searcher would type ("how do I stop emails going to spam" rather than a 200-word forum post). Merge questions that one answer would satisfy. Keep the most common original wording as a note for writers.
6. **Tag each question.**
   - **Stage:** learning (what is), problem (why is my, how to fix), comparing (vs, best, which), buying (cost, pricing, worth it), using (how to set up, how to do X in [product]).
   - **Type:** definition, how-to, comparison, cost, troubleshooting, yes or no, list.
   - **Sources:** People Also Ask, related search, Reddit, forum, question keywords.
   - **Demand evidence:** measured volume with source, or "seen on N seeds' People Also Ask", or "Reddit thread, N replies". Never invent a volume.
7. **Assign a home.**
   - **Own page** when the question has measured volume and its own results page shows dedicated articles, or when 5 or more questions share one answer area.
   - **Section** in an existing or planned article when the question belongs to a broader topic (name the page).
   - **FAQ** on a product, pricing or feature page for buying and using questions.
   - **Help doc** for product-specific how-tos.
   - **Skip** when off-audience, unanswerable honestly, or about a competitor's product only.
8. **Check coverage.** Search the site (sitemap or `site:` search) for each question. Mark covered, partly covered (mentioned but not answered directly) or missing.
9. **Prioritise.** Missing questions at the comparing and buying stages, seen in two or more sources, come first. Then problem questions with volume. Learning questions last unless they anchor a hub.

## Output

```markdown
## Question bank: <topic>, <market>, <date>
Seeds: <list>. Sources: <People Also Ask (n), Reddit (n threads), forums (n), question keywords (<tool>, date)>.
<n> questions after merging, <n> missing on the site.

### Top 10 to answer next
| Question | Stage | Home | Why now |

### Full bank
| Question | Stage | Type | Sources | Demand evidence | Home (page or URL) | Covered | Priority |

### Writer notes
- Wording people use: "<phrase>", "<phrase>"
- Clusters that deserve their own page: <cluster>: <questions>
```

## Quality checks

- Every question lists at least one source seen in this session; none are invented to fill a pattern.
- No volume appears without a named tool and date.
- Duplicates are merged: one answer, one row.
- Every question has a home, including skips with a reason.
- Questions about competitors' products are kept only if your answer would be honest and useful to a buyer.
- The market and language are stated.

## Common mistakes

- **Generating questions from a template** and calling it research. "What is X", "why X", "how X" are search patterns; keep only questions you saw.
- **One page per question.** Most questions are sections or FAQ answers; give a question its own page only when its results page shows dedicated articles.
- **Keeping forum wording as headings.** Rewrite into the searcher's phrasing, and keep the original as a writer note.
- **Ignoring buying-stage questions.** "Is [category] worth it for a small team" converts better than another definition.
- **Treating People Also Ask as volume.** It shows that a question exists, not how often it's searched.
- **Mining old threads.** Product and pricing questions change; prefer recent threads.

## Related skills

- `ai-question-research`: the questions buyers ask AI assistants, as prompts to track.
- `community-question-mining`: questions from your own community, support and comments.
- `reddit-pain-points`: pain points and language from Reddit threads.
- `featured-snippet-optimizer`: shape the answers to win snippets.
- `keyword-research`: size and score the topics behind the questions.
- `topic-cluster-map`: place question pages and sections into hubs.
- `content-brief`: brief a writer on a page built from a question cluster.
