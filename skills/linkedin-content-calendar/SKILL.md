---
name: linkedin-content-calendar
description: "Plans a month of LinkedIn posts for a founder, an executive team or a company page: 3-4 content pillars tied to the business goal, a cadence set by the hours the author really has, a format mix (text, image, document carousel, poll, video), and one row per post with the idea, the real material behind it, the hook direction, CTA, owner and due date, plus an engagement routine and a review after week four. Use when someone asks for a LinkedIn content calendar, a month of LinkedIn posts, a LinkedIn posting plan or schedule, content pillars for LinkedIn, or what to post on LinkedIn this month."
license: MIT
compatibility: "Any AI agent. A spreadsheet or table tool helps to hold the calendar. LinkedIn analytics are optional and pasted or exported, since LinkedIn blocks plain web fetches."
metadata:
  title: "LinkedIn content calendar"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, mind_grep, create_sheet, edit_sheet_rows, import_csv_to_sheet, save_task (Slate MCP); Brand Kit, Brain, Calls, Sheets and Tasks in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/linkedin-content-calendar"
  author: "Slate"
  version: "1.0.0"
---

# LinkedIn content calendar

Plans a month of LinkedIn posts that a real person can keep up: 3-4 pillars that connect what the author knows to what the business needs, a cadence set by the hours they actually have, a deliberate format mix, and one row per post naming the idea and the real material behind it. Generic calendars fill thirty slots with themes nobody can write ("Motivation Monday") and stall by week two. This one schedules only posts with a story, number, decision or opinion behind them, turns the empty slots into interview questions for the author, and ends with a review that judges pillars by the conversations they started rather than by likes. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Plan our LinkedIn for next month", "LinkedIn content calendar", "what should our CEO post this month", "LinkedIn posting schedule", "content pillars for LinkedIn", "a month of LinkedIn posts around our launch".
- One founder's profile, several executives, or a company page (or a page plus its leaders).
- Not for writing each post: use `linkedin-post-writer`.
- Not for a calendar across blog, email and social: use `editorial-calendar-builder`.
- Not for a founder's themes and channels beyond one month: use `founder-brand-strategy`.
- Not for ready-to-share posts for the whole team: use `employee-advocacy-kit`.

## What you need

Required:
- **Whose account**: one named person, several, or the company page.
- **The month and its goal**: pipeline conversations, hiring, a launch, authority on a topic, an event.
- **Time and help**: hours a week the author can give, and who drafts (the author, a marketer, an agency).

Ask for, or assume and state:
- **Reader**: the buyer role. Default: the Brand Kit's ideal customer.
- **Dated moments** this month: launches, events, webinars, hires, customer milestones.
- **Raw material**: customer stories (with permission status), numbers the company owns, recent decisions, opinions the author holds, questions sales and support keep hearing, long-form pieces to reuse.
- **3-5 of the author's past posts** and, optionally, their LinkedIn analytics for the last 90 days.
- **Approval rules**: who signs off, and topics that need legal or PR review. Default: the author approves every post.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, competitors and CTAs. Calls (app only) surfaces the questions and objections customers raise most, which make strong posts. Brain holds positions and decisions the team saved. Sheets holds the calendar, and its AI columns can draft a first hook direction per row. Tasks gives each draft an owner and a due date.
- **With the Slate MCP server:** `get_brand_context` for audience, products and CTAs; `mind_grep` with a `query` ("customer story", "launch") for saved material; `create_sheet` with `name` and `columns` (each a `name` and a `data_type` such as `text`; store dates as ISO text), then `edit_sheet_rows` with `mode: "add"` and `rows` keyed by the returned column IDs; or `import_csv_to_sheet` (`gridId` from `list_grids`, `csvContent`, `sheetName`). `save_task` with `title`, `brief`, `dueAt` and `assignee` creates one task per draft. Calls isn't available through MCP yet. LinkedIn analytics aren't in Slate: export them from LinkedIn and paste.
- **Without Slate:** a CSV the team imports into its spreadsheet or project tool; analytics exported from LinkedIn's post or page analytics.

## Procedure

1. **Set the goal and one measure for it.** Pipeline: inbound messages and sales calls where the buyer mentions a post. Hiring: applicants who cite the posts. Launch: signups from the link in the comments. Authority: comments and follows from target-reader job titles, invitations to speak. Impressions and likes are context, never the measure.
2. **Inventory the material.** One line per item: dated events, customer stories (permission: named, anonymised, internal only), owned numbers, decisions, opinions, recurring customer questions, long-form to reuse. Aim for about one and a half items per planned post, so weak ones can be dropped.
3. **Set 3-4 pillars.** For each: a name, what it covers, why the author has the right to speak on it, and how it serves the goal. A default founder mix: **expertise** (how to do the reader's job better) about 40%; **building the company** (decisions, mistakes, numbers) about 30%; **customers and market** (patterns, stories, data) about 20%; **offer** (product, hiring, events) at most 10%, so no more than one post in ten asks for anything. A company page leans on customer proof, product, team and events. Test each pillar: can you list five posts for it from step 2? If not, merge or drop it.
4. **Set the cadence from time, not ambition.** Ask how long a post takes the author today; if unknown, plan on about an hour per self-written post and adjust after week one. Defaults: 2 posts a week for a founder writing alone; 3 with an editor drafting from interviews; 4-5 only with a dedicated writer and a backlog. A steady month beats a strong first week. Days: from the author's analytics if pasted, otherwise weekday mornings in the reader's time zone as a first test.
5. **Pick a format per post.** Text by default. Image only with a real photo, screenshot or chart. Document carousel for frameworks, step lists and data, about one every two weeks. Poll only with a real decision to inform and a plan to post the result. Video only if the author is comfortable on camera. No format more than twice in a row.
6. **Fill one row per post.** Date, pillar, post type (story, lesson, contrarian take, data, how-to, announcement), the one idea in a sentence, the source material, a hook direction (the angle, not the final line), format, CTA (none, question, soft offer, link in first comment), owner, draft due date (two working days before posting), approver, status. Sequence rules: the same pillar never twice in a row; no two story posts back to back; every week has at least one post built on a dated event or an owned number; an offer post follows a value post on the same theme; one open slot every week or two for something timely.
7. **Flag the gaps.** A row without source material gets status "needs input" and the one question that would fill it. Collect those into a 20-30 minute interview for the author; one conversation usually fills a month. Never fill a row with an invented anecdote or number.
8. **Add the engagement routine.** A named list of 10-20 people the buyers follow, to comment on most weekdays with something substantive; reply to comments in the first hours after posting; post the link comment straight after publishing. No engagement pods: they bring comments from the wrong people.
9. **Set the review.** After week four, with pasted analytics, compare pillars and formats on the step 1 measure first, then comments from target-reader titles, profile views and followers. Keep pillars that started conversations, change the post type or format of pillars that earned only likes, and drop a pillar after two months with nothing. With 8-12 posts, act only on large differences.
10. **Hand over** the calendar, the pillar summary, the interview questions and the review date. A filled example: `references/example-month.md`.

## Output

A sheet or CSV with one row per post, plus a one-page summary.

```markdown
## LinkedIn calendar: <author or page>, <month>
Goal: <goal> · Measure: <measure> · Cadence: <n> posts a week · Drafted by: <who> · Approver: <who>

### Pillars
| Pillar | Covers | Right to speak | Share | Serves the goal by |

### Calendar
| Date | Pillar | Type | One idea | Source material | Hook direction | Format | CTA | Owner | Draft due | Status |

### Needs input (interview questions)
1. <question that fills row n>

### Engagement routine
Accounts to comment on: <names>. Reply window: <hours>. Link comment: right after posting.

### Review on <date>
What we'll compare, and the keep / change / drop rules.
```

## Quality checks

- Every scheduled post names real source material, or it's marked "needs input" with a question.
- Pillar shares add up to 100%, the offer pillar is 10% or less, and each pillar has five possible posts.
- The cadence fits the stated hours; nobody is asked to write five posts a week alone.
- Sequence rules hold: no pillar twice in a row, no back-to-back stories, one event or number post a week, open slots kept.
- Formats are justified by the material (a carousel has steps or data; an image has a real visual).
- The measure is tied to the goal, and the review date is set.
- No invented stories, numbers or customer names anywhere in the plan.

## Common mistakes

- **Thirty posts for a month.** A calendar the author can't keep is worse than none. Plan what the hours allow.
- **Pillars as topics, not rights.** "AI" isn't a pillar. "What we learned rolling out AI to 200 support agents" is, because the author lived it.
- **Filling slots with filler.** Holiday posts and generic quotes train the audience to scroll past. Leave the slot open.
- **Too much offer.** Every post that asks for something spends trust. One in ten, after value.
- **Judging by likes.** Likes come from peers; pipeline comes from buyers. Count conversations.
- **Ignoring comments.** Posting and leaving loses the discussion that spreads the post.

## Related skills

- `linkedin-post-writer`: write each post in the calendar.
- `founder-brand-strategy`: the themes and channels behind the pillars.
- `carousel-writer`: the document carousels in the plan.
- `story-bank`: stock the material inventory with sourced stories.
- `editorial-calendar-builder`: when LinkedIn is one channel in a wider plan.
- `employee-advocacy-kit`: posts for the rest of the team to share.
