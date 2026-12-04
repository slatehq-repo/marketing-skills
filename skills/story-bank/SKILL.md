---
name: story-bank
description: "Builds and maintains a story bank: finds customer, founder, product and team stories in call and interview transcripts, support threads, win-loss notes and founder notes, writes each as a reusable unit (premise, tension, turn, outcome, proof, verbatim quotes, source and permission status), tags it by theme, persona, funnel stage and channel, and maps the gaps, so writers pull a sourced story instead of inventing an anecdote. Use when someone asks for a story bank, a library of customer stories or proof points, founder stories for LinkedIn or talks, anecdotes for content, or to mine calls and interviews for stories."
license: MIT
compatibility: "Any AI agent. Needs the user's source material (transcripts, notes, tickets, docs); a spreadsheet or table tool helps to store the bank."
metadata:
  title: "Story bank"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_sheet, edit_sheet_rows, get_sheet_rows, mind_grep (Slate MCP); Calls, Knowledge Base, Sheets, Brain and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/story-bank"
  author: "Slate"
  version: "1.0.0"
---

# Story bank

Turns the stories already sitting in calls, interviews, support threads and founders' heads into a library writers can use: each story written once as a short unit with its tension, turn and outcome, its proof graded by source, its quotes verbatim with where they were said, and a clear status for whether it can be used in public. Tags by theme, persona, funnel stage and channel make the right story easy to find, and a gap map shows which messages have no story behind them yet. A generic prompt asked for "customer stories" invents plausible ones; this skill only files what a source can back. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build a story bank", "collect our customer stories", "we need founder stories for LinkedIn", "find anecdotes for the keynote", "proof points library", "mine our calls for stories", "what stories do we have about <theme>".
- Setting up a content programme, before a messaging refresh, or each quarter to add new stories and retire stale ones.
- Not for writing one full customer case study: use `case-study-writer`.
- Not for patterns, objections and pains across calls: use `call-insights` or `interview-synthesis`.
- Not for short praise from reviews: use `testimonial-finder`.
- Not for a founder's themes, cadence and channels: use `founder-brand-strategy`.

## What you need

Required:
- **Source material**: call or interview transcripts, customer emails, support threads, win-loss notes, founder notes or talk recordings, internal "wins" messages, changelog entries. Quotes come only from transcripts or written words.

Ask for, or assume and state:
- **Themes to tag against**: the brand's messaging pillars or the 3–6 problems the product solves. If none exist, derive working themes from the Brand Kit or the website and mark them provisional.
- **Personas and funnel stages** used by the team. Default: the Brand Kit's audience, and three stages (problem aware, evaluating, customer).
- **Permission rules**: who can approve naming a customer and what counts as internal only. Default: every customer story is internal only until approved.
- **The existing bank**, if any, so new stories are merged rather than duplicated.
- **Where the bank lives**: a sheet with one row per story is the default.

## Data and tools

- **In Slate:** Calls finds pains, questions, objections and the customer's own phrases in recorded customer calls, each with a short quote and a link to the moment it was said; names are redacted in those quotes, so record the account and get permission separately. Knowledge Base holds uploaded interview transcripts, founder documents, decks and win-loss notes. Sheets holds the bank, one row per story, and AI columns can draft the short versions for every row. Brain holds notes and decisions the team saved. Brand Kit gives the themes, audience and product facts.
- **With the Slate MCP server:** `get_brand_context` for themes, audience and products; `get_sheet_rows` to read an existing bank before adding; `create_sheet` with the bank's columns for a new one; `edit_sheet_rows` with `mode: "add"` to add stories and `mode: "update"` to change status or verification dates; `mind_grep` with a `query` (for example "customer", "launch", "lesson") to find saved team notes. Calls and Knowledge Base aren't available through MCP yet: paste transcripts or use the Slate app.
- **Without Slate:** paste transcripts and notes; keep the bank in a spreadsheet or a database table with the columns in the output.

## Procedure

1. **Set the frame.** Write down the themes, personas, funnel stages and channels you will tag with, and the permission levels: **Public, named** (written approval), **Public, anonymised**, **Internal only**, **Needs approval**.
2. **Log the sources.** One line each: what it is, date, owner, and any restriction (NDA, internal meeting, a customer who asked not to be quoted).
3. **Mine for moments.** Read each source for signals: a before and after, a number, a surprise, a mistake, a hard decision, a vivid detail, a phrase only a customer would say. Note each candidate with its location (timestamp, page, line). Story types to look for: customer change, customer moment (a smaller scene), founder origin, founder lesson or mistake, why a feature exists, behind the scenes, and a data moment (a number with a scene around it).
4. **Test every candidate.** Score 0–2 on five points: **tension** (something at stake), **specificity** (a role, a place, a time, a detail), **truth** (backed by the source), **permission** (usable in the channels it's meant for), **usefulness** (supports a theme for a persona). Keep candidates scoring 7 or more with tension and truth both at 2. Park the rest with a one-line reason; a parked story can return when the missing piece is found.
5. **Write each story as a unit.** Premise in one line. Beats: setting, tension, turn, outcome, in 3–6 sentences, using the source's facts only. Proof: each number with baseline, period, source and grade (**Verified** from data or a report, **Stated** by a customer or teammate, **Unverified**). Quotes: verbatim, speaker role, location. Then a 25-word and a 75-word version ready to drop into a post or talk, and a "don't say" line for anything the story must not be used to claim.
6. **Tag and link.** One primary theme (and at most one secondary), persona, funnel stage, best channels. Merge duplicates (the same event told by two people) into one unit with both sources; record any conflict between them.
7. **Map the gaps.** Count stories per theme by persona and by stage. Mark every empty or single-story cell. For each gap, write two or three "story hunt" questions for upcoming customer calls or interviews.
8. **Set upkeep.** Give every story an owner, a last-verified date and a review date (stories with numbers: re-check within 12 months; customer stories: confirm the customer is still a customer before reuse). Add a usage column so the same story isn't overused in one channel.
9. **Hand over** the bank, the gap map, the five stories most worth using now (with why) and the story hunt questions.

## Output

A sheet with one row per story, plus a short summary.

| Column | Content |
|---|---|
| ID | ST-001 |
| Title | Short, descriptive |
| Type | Customer change / customer moment / founder origin / founder lesson / feature origin / behind the scenes / data moment |
| Premise | One line |
| Beats | Setting · tension · turn · outcome |
| Proof | Number, baseline, period, source, grade |
| Quotes | Verbatim, speaker role, source and location |
| Permission | Public named / public anonymised / internal only / needs approval |
| Theme, persona, stage | Tags |
| Best channels | Blog, LinkedIn, sales deck, talk, email, ad |
| Short versions | 25 words; 75 words |
| Don't say | Claims the story can't support |
| Source log | Links or file names |
| Owner · last verified · review by | Upkeep |
| Used in | Where and when |

```markdown
## Story bank update: <date>
Sources read: <n> (<types>). Stories added: <n>. Parked: <n>. Retired or due for review: <n>.

### Use these first
1. <ST-ID> <title>: <why now, which piece it fits>

### Gaps
| Theme | Persona A | Persona B | Problem aware | Evaluating | Customer |
| <theme> | 2 | 0 | 1 | 0 | 1 |

### Story hunt questions
- <theme / gap>: "<question for the next customer call>"
```

## Quality checks

- Every story traces to a logged source with a location; nothing was invented or merged from different events.
- Every quote is verbatim; every number has its grade and source.
- Permission status is set for every story, and nothing marked public lacks a recorded approval.
- Each kept story has real tension; parked candidates have reasons.
- Tags use only the agreed themes, personas and stages.
- Duplicates are merged and conflicts between sources are noted.
- Every story has an owner and a review date.

## Common mistakes

- **Collecting logos, not stories.** "Acme uses us" has no tension and no turn; it belongs in a customer list, not the bank.
- **Polishing quotes.** The customer's rough words are the point; edit only filler.
- **Storing stories without permission status.** The first public use of an internal-only story can cost a customer relationship.
- **One giant document.** Writers can't search a 40-page file. One row per story, with tags.
- **Never retiring anything.** Old numbers and former customers creep into new content unless review dates exist.
- **Only success stories.** Founder mistakes and hard calls are often the most useful material for posts and talks.

## Related skills

- `case-study-writer`: develop a strong customer story from the bank into a full case study.
- `call-insights`: patterns and quotes across many calls, to feed the bank.
- `interview-synthesis`: themes from a batch of interviews before mining them for stories.
- `linkedin-post-writer`: turn a founder story into a post.
- `thought-leadership-angles`: build a point of view around the bank's lessons.
- `testimonial-finder`: short praise to pair with a story.
