---
name: editorial-calendar-builder
description: "Builds a dated editorial calendar the team runs from: one row per piece with working title, pillar, format, buying stage, keyword, call to action, channels, owner, editor and approver, brief, draft and publish dates worked back from lead times, and a status, plus flex slots, refresh slots and blackout dates, checked against each person's capacity and delivered as a Sheet or CSV. Use when someone asks for an editorial calendar, a content calendar, a publishing schedule, a content plan for next month or quarter, who writes what and when, or to turn a strategy or a list of ideas into dates."
license: MIT
compatibility: "Any AI agent. Works from a strategy, a pillar list or a list of ideas. A spreadsheet tool or Slate Sheets holds the result; keyword data is optional."
metadata:
  title: "Editorial calendar builder"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "query_artifacts, create_sheet, edit_sheet_rows, list_grids, import_csv_to_sheet, save_task, keyword_research (Slate MCP); Sheets, Artifacts, Tasks, Brand Kit and Schedules and Signals in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/editorial-calendar-builder"
  author: "Slate"
  version: "1.0.0"
---

# Editorial calendar builder

Turns a content strategy, a pillar list or a pile of ideas into a dated calendar: every piece has an owner, an editor, an approver, and brief, draft and publish dates worked back from realistic lead times. It checks each person's load week by week, keeps slots free for timely topics and page refreshes, respects launches, holidays and freeze dates, and delivers a sheet with a status workflow the team updates every week. A calendar built this way shows bottlenecks before they become missed dates. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and calls to action.

## When to use

- "Build an editorial calendar", "content calendar for Q3", "publishing schedule", "plan next month's content", "who's writing what and when", "put these 20 ideas on a calendar".
- After `content-strategy`, to make it operational; or each month or quarter to plan the next period.
- Not for choosing pillars, formats and cadence: use `content-strategy` first.
- Not for a month of LinkedIn posts: use `linkedin-content-calendar`.
- Not for reacting to today's news: use `newsjacking-planner` to fill the flex slots.
- Not for timing content to seasonal demand from Trends data: use `seasonality-planner`, then place its dates here.

## What you need

Required:
- **What to schedule**: a strategy document, a pillar list with formats and cadence, or a list of ideas.
- **Horizon**: a month or a quarter (default: a quarter, with the first month in full detail).
- **The team**: names, roles (writer, editor, approver, expert), hours a week each, planned time off.

Ask for, or assume and state:
- **Fixed dates**: launches, events, webinars, holidays, code or content freezes, end of quarter.
- **Publishing days**: default Tuesday to Thursday for B2B; say it's a default.
- **Lead times**: the team's real ones, or the defaults below.
- **Refresh list**: pages that need updating, from `content-audit` or `content-refresh`.
- **Where the calendar lives**: Slate Sheets, Google Sheets, Airtable, Notion or a project tool.

## Data and tools

- **In Slate:** Brand Kit gives audience, products and CTAs for each row. Artifacts holds the strategy document if one was made in Slate. Sheets holds the calendar, and its AI columns can draft a brief outline per row. Tasks assigns each piece to its owner. Semrush adds volume to rows that target search. Schedules and Signals (app only) can run a weekly check of the calendar and alert the owner only when a piece slips.
- **With the Slate MCP server:** `query_artifacts` with `view: "repository"` and `q` finds a strategy document, `view: "detail"` with `artifact_uid` reads it. `create_sheet` with `name` and `columns` (each a `name` and a `data_type` such as `text`, `number` or `url`; store dates as ISO text) returns column IDs; then `edit_sheet_rows` with `mode: "add"` and `rows` keyed by those column IDs fills it. Alternatively build a CSV, find a grid with `list_grids` and load it with `import_csv_to_sheet` (`gridId`, `csvContent`, `sheetName`). `save_task` with `title`, `brief`, `dueAt` and `assignee` creates a task per piece. `keyword_research` with `view: "overview"` fills volume for search-led rows (uses credits). Schedules aren't available through MCP.
- **Without Slate:** produce the CSV and import it into the team's spreadsheet or project tool; set reminders there. Nothing in the method needs paid data.

## Procedure

1. **Collect the inputs in one message** (strategy, horizon, team, fixed dates, refresh list, tool). Default anything missing and list the defaults in the output.
2. **Set the frame.** Publishing days, the horizon's working days, and lead times per format. Defaults, in working days before publish (replace with the team's history when known):

   | Format | Brief approved | Draft due | Edit done | Final approval |
   |---|---|---|---|---|
   | Standard article | −15 | −8 | −4 | −2 |
   | Cornerstone guide or report | −30 | −15 | −8 | −4 |
   | Case study (customer sign-off) | −25 | −12 | −7 | −5 |
   | Newsletter issue | −5 | −3 | −2 | −1 |
   | Refresh of an existing page | −8 | −5 | −3 | −2 |

3. **Compute capacity per person per week.** Hours available ÷ hours per piece for their role (example planning figures for a standard article: writer 6–10 hours, editor 1–2, approver 0.5). Plan to 70% of each person's hours. Mark time off.
4. **Place the anchors first.** Launches and events, with the content that must precede them (explainers before a launch, the guide before the webinar). Content meant to rank before a seasonal peak publishes 4–8 weeks ahead of it; email and social content 1–2 weeks ahead. Mark blackout dates (holidays, freezes) where nothing publishes.
5. **Fill the remaining slots.** About 70% planned pillar pieces, 20% "Flex: timely" slots left open, 10% refreshes. Rotate pillars so each appears at least once a month and none runs three times in a row; mix formats; balance buying stages against the strategy's goal. Respect dependencies: a pillar page before its cluster pieces, research before the posts built from it.
6. **Complete every row**: working title, pillar, format, buying stage, primary keyword and intent if search-led, call to action, distribution channels, owner, editor, approver, the four dates worked back from publish, status "Scheduled", and links to the brief once it exists.
7. **Check the load.** For each person and week, sum the planned hours. Any week over 100% of their planned hours gets a piece moved, reassigned or cut. Flag a single person on the critical path of many pieces (often the approver or the expert).
8. **Set the workflow.** Statuses in order: Idea, Backlog, Scheduled, In brief, In draft, In edit, In review, Ready, Published, plus Killed with a reason. Each status has an exit condition (brief approved, draft submitted, edits accepted, approvals in).
9. **Build it** in the chosen tool with the columns below, plus views by week, owner, status and pillar. Create tasks per piece if the team works from tasks.
10. **Set the rituals and hand over.** Weekly 20-minute status check (next two weeks, blockers, flex slot decisions); monthly review of the next month and last month's results; quarterly re-plan. List unassigned rows and open questions.

## Output

The calendar (sheet or CSV) and a short summary.

```markdown
## Editorial calendar: <team>, <start>–<end>
Defaults used: <publishing days, lead times, capacity>. Blackout dates: <dates>.
Pieces: <n> planned, <n> flex, <n> refresh. Load: <highest week and person, % of planned hours>.

| ID | Working title | Pillar | Format | Stage | Keyword | CTA | Channels | Owner | Editor | Approver | Brief | Draft | Edit | Publish | Status | Brief link | Live URL | Notes |

### Risks
- <week>: <person> at <n>% of planned hours. Proposed change: …
### Open questions
- …
```

## Quality checks

- Every row has an owner, an editor or approver, four dates in the right order, and a status.
- No person exceeds their planned hours in any week; any exception is listed under risks.
- Every date falls on a working day and outside blackout dates.
- Each pillar appears at least once a month; flex and refresh slots exist.
- Dependencies run in order (pillar before clusters, research before derivatives, launch content before launch).
- Defaults are labelled as defaults; nothing claims a team's lead time it wasn't given.

## Common mistakes

- **Scheduling only publish dates.** Without brief and draft dates, a piece is late before anyone notices.
- **Planning at 100% capacity.** One sick day or slow approval breaks the month. Plan to 70%.
- **The forgotten approver.** One executive approving twelve pieces in a week becomes the bottleneck.
- **No flex slots.** Timely topics then displace planned work and nothing ships on schedule.
- **Frequency as a goal.** Publishing more often isn't a ranking signal; consistent quality is what compounds.
- **Updating the date without updating the page.** Refresh slots are for real changes.

## Related skills

- `content-strategy`: pillars, formats and cadence the calendar is built from.
- `content-brief`: the brief due for each row.
- `newsjacking-planner`: what goes in the flex slots.
- `content-refresh`: which pages fill the refresh slots.
- `seasonality-planner`: dates of seasonal demand peaks.
- `content-distribution`: the channels column, planned per piece.
- `linkedin-content-calendar`: the social calendar that runs alongside.
