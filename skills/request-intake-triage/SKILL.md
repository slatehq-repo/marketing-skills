---
name: request-intake-triage
description: "Turns incoming marketing requests from a form, email, Slack or a pile of notes into clean tasks with an owner: checks each request has a goal, audience, real deadline and approver, merges duplicates with work already in the queue, sorts it by type, scores priority from impact, urgency and effort against the quarter's goals, flags deadlines shorter than the type's lead time, routes it to an owner by rule, and drafts a reply telling the requester what happens next. Use when someone asks to triage marketing requests, sort the request backlog, turn these asks into tasks, set up a marketing intake process, decide who should own this, or stop requests from getting lost. Requires Slate (slatehq.com): Tasks."
license: MIT
compatibility: "Needs a place to create and update tasks. Built into Slate: Tasks through the app or MCP server; Slack channels and scheduled triage runs in the app. Without Slate, the same intake rules, scoring and routing work in any project tool (Asana, Jira, ClickUp, Trello) or a spreadsheet."
metadata:
  title: "Request intake triage"
  category: "Marketing operations and automation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_tasks, save_task, comment_on_task, mind_read, mind_grep (Slate MCP); Tasks, Slack (Integrations), Schedules and Brain in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/request-intake-triage"
  author: "Slate"
  version: "1.0.0"
---

# Request intake triage

Takes the requests that reach marketing ("can we get a one-pager for Thursday?", "the pricing page has a typo", "we need a webinar in March") and turns each into one of four outcomes: a task with an owner, a due date and a definition of done; a question back to the requester; a merge into work already planned; or a clear "not now" with the reason. Every request is checked for the same fields, scored the same way against the quarter's goals, and routed by written rules, so priority stops depending on who asked loudest. A generic prompt turns every message into a task; this skill turns away vague, duplicate and off-goal requests politely and on the record.

> **Requires Slate.** This skill runs on the Tasks queue from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Triage these requests", "sort the marketing backlog", "turn this Slack thread of asks into tasks", "who should own this", "set up an intake process for sales and product requests", "we keep losing requests".
- A weekly or daily intake pass over a request form, a requests channel or an inbox.
- Not for writing the brief of one accepted request in depth: use `creative-brief` or `content-brief`.
- Not for a recap of everything said in Slack: use `slack-digest`.
- Not for scoping paid client work: use `sow-and-scoping`.
- Not for planning the quarter's content: use `editorial-calendar-builder`.

## What you need

Required:
- **The requests**: pasted text, a form export, an email thread, or the Slack channel they arrive in. Keep each request's sender, date received and original wording.
- **Owners by request type**: who handles content, design, web, email, events, paid, sales enablement, PR, data requests. If missing, propose a table from the team list and confirm it once.

Ask for, or assume and state:
- **This quarter's goals** (2–4), so impact can be scored. If none are written, ask for them; without them, score impact as "unknown" rather than guessing.
- **Lead times by type**: default to `references/request-types.md`, labelled as defaults until the team replaces them.
- **Capacity signal**: the most open high-priority tasks one owner should carry (default 5).
- **Where replies go**: back in the requester's thread, a comment on the task, or a draft for the user to send.

## Data and tools

- **In Slate:** Tasks is the queue: tasks with title, brief, state (to do, doing, blocked, done, cancelled), priority, due date, assignee, project and tags, plus a comment thread with mentions. If the workspace mirrors tasks to ClickUp, new tasks show there too and Slate's task stays the record. Slack (app only) reads a requests channel connected to the workspace, so the intake pass can start there. Schedules (app only) runs the pass every morning or every Monday. Brain holds past decisions (the agreed owners table, "no new webinars this quarter").
- **With the Slate MCP server:** `query_tasks` with `view: "list"` (filters `state`, `assignee`, `projectId`, `tagId`, `due`; up to 100 per page) to find duplicates and owners' load, `view: "detail"` for one task and its comments, `view: "projects"` and `view: "tags"` for IDs. `save_task` without `taskUid` creates (`title`, `brief`, `state`, `blockedReason` of up to 300 characters when blocked, `priority` 1 urgent to 4 low, `dueAt` in ISO 8601, `assignee`, `projectId`, `tagIds`, `attachments` with a link to the original request). Updates need `taskUid` and the `expectedRevision` from a fresh read; a conflict means someone changed it, so re-read before deciding. `comment_on_task` adds a merged request or a reply, mentioning people as `[@Name](user:<id>)`. Assignees are `user:<id>` of a workspace member: reuse IDs from existing tasks or ask; never guess. Assigning `agent` hands the work to Slate's agent, which starts a run; do it only when asked. `mind_read` and `mind_grep` read past decisions. Slack and Schedules aren't available through MCP.
- **Without Slate:** the team's project tool or a shared sheet with the same fields, and the requests pasted in. Everything below applies.

## Procedure

1. **Collect the batch.** One row per request: ID, requester, team, date received, source, original text. Split messages that hold two asks into two requests; join follow-ups to their original.
2. **Load the rules and the queue.** Owners table, goals, lead times, capacity, past decisions. List open tasks with their tags and owners, so duplicates and load are visible.
3. **Parse each request** into: deliverable (what exactly), goal (what it should change), audience, channel, deadline and the reason for it (a fixed event date, a launch, or "ASAP"), approver, inputs already available, budget. Classify the type with `references/request-types.md`.
4. **Check completeness** against the type's required fields. Missing any: the outcome is "needs info". Write at most three questions, in one message, that unblock the work ("Who approves the final copy?", "Is the 14th fixed by the event or flexible?").
5. **Find duplicates** in the open queue and in the batch: same deliverable for the same launch, audience or page. A duplicate becomes a comment on the existing task with the new requester's details, and the requester is told where the work already sits.
6. **Decide the outcome:**
   - **Accept**: complete, fits a goal or a fixed commitment, no duplicate.
   - **Needs info**: required fields missing.
   - **Redirect**: a self-serve answer exists (an approved template, an existing asset, a published page) or another team owns it.
   - **Not now**: doesn't serve a current goal and has no fixed date. Give the reason and when it will be reconsidered.
7. **Score priority** for accepted requests, each 1–3: impact (3 = moves a current goal or protects revenue or reputation; 1 = nice to have), urgency (3 = fixed external date inside the lead time, or something broken and public; 1 = no date), effort (1 = under 2 hours, 2 = a day or two, 3 = more). Map: urgent (1) only for broken-and-public or legal problems; high (2) when impact plus urgency is 5–6; medium (3) for 3–4; low (4) otherwise. Effort decides order within the same priority: small first.
8. **Check the deadline against the lead time.** If the requested date is shorter than the type's lead time, mark it "rush", keep the requested date visible, and propose the date the team can meet. A rush needs the owner's yes.
9. **Route.** Owner from the table. If that owner already carries more high-priority open tasks than the capacity signal, propose the next date they can start or a second owner, and flag it for the marketing lead. No owner match: leave it unassigned and say who you think should own it.
10. **Write the tasks.** Title: verb, deliverable, for whom ("Write launch email for <feature> to trial users"). Brief: the parsed fields, the original request quoted, definition of done (format, length, approver, where it ships). Priority, due date (the agreed date; the requested one in the brief if different), tag by type, project. "Needs info" requests become blocked tasks whose reason names the questions and who must answer.
11. **Draft the replies**: accepted (owner, date, what they'll receive), needs info (the questions), redirected (where to go), not now (why, when to ask again). One short message each, polite and specific. Post them only where the user says.
12. **Log the batch** in the triage table below and report counts by outcome and any owner over capacity.

## Output

```markdown
## Request triage: <date>, <n> requests (<sources>)
Accepted <n> · Needs info <n> · Merged <n> · Redirected <n> · Not now <n>. Over capacity: <owner, open high-priority tasks>.

| # | Request (short) | Requester | Type | Outcome | Impact/Urgency/Effort | Priority | Owner | Due (asked / agreed) | Task |
|---|---|---|---|---|---|---|---|---|---|
| 1 | One-pager for <event> | <name>, Sales | Sales enablement | Accept, rush | 3/3/2 | High | <owner> | <date> / <date> | <task link> |

### Questions sent
- #<n> to <requester>: <questions>

### Not now
- #<n>: <reason>; reconsider at <date or event>.

### Replies (drafts)
- #<n> to <requester>: "<message>"
```

Task brief template:

```markdown
**Deliverable:** <what, format, length>
**Goal:** <what it should change; which quarter goal>
**Audience and channel:** <who sees it, where>
**Deadline:** <date> because <reason>. Requested: <date>.
**Approver:** <name>
**Inputs:** <links, assets>
**Done when:** <check the approver will apply>
**Original request:** "<quoted>" (<requester>, <date>, <source>)
```

## Quality checks

- Every request in the batch has exactly one outcome and appears in the table.
- No task was created without an owner decision (a named owner, or unassigned with a stated suggestion).
- No assignee ID was guessed; mentions use real member IDs.
- Duplicates were merged into existing tasks, not recreated.
- Each "rush" shows both dates and is waiting on the owner's yes.
- Priority scores use the written goals; no goal means impact marked "unknown", not invented.
- Original wording is kept in every brief.

## Common mistakes

- **Everything urgent.** If more than a fifth of open tasks are high or urgent, the scale has stopped meaning anything; raise it with the marketing lead.
- **Accepting vague asks.** "Some content for the launch" becomes a week of rework. Ask the three questions first.
- **Taking "ASAP" as a date.** Ask what happens if it lands a week later; that answer is the urgency.
- **Silent "no".** Requests that just disappear come back louder. Every "not now" gets a reason and a date.
- **Duplicates as new tasks.** Two people briefing the same launch email produces two emails.
- **Routing by name instead of rule.** Write the owners table down so the next triage gives the same answer.

## Related skills

- `creative-brief`: expand an accepted design or campaign request into a full brief.
- `content-brief`: brief a writer on an accepted content request.
- `slack-digest`: a recap of what the marketing channels discussed.
- `editorial-calendar-builder`: place accepted content requests on the calendar.
- `scheduled-routines`: run the intake pass on a schedule.
