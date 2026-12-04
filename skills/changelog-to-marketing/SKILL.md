---
name: changelog-to-marketing
description: "Turns each week's shipped changes into marketing: collects what shipped from Slate Tasks or pasted release notes, sorts it into highlights and one-line fixes, writes the week's changelog entry (intro, highlighted items with label, area, summary, visual and guide link, plus an improvements-and-fixes list), derives social posts per highlight, in-app notes and a monthly roundup email, saves drafts to the CMS and files review and publish tasks with owners. Use when someone asks to turn shipped work into a changelog, run the weekly changelog, write a weekly product update or 'what's new' post, or send a monthly product roundup. Requires Slate (slatehq.com): Tasks, Brand Kit and publishing to WordPress, Webflow or Sanity."
license: MIT
compatibility: "Needs Slate Tasks, the Brand Kit and a WordPress, Webflow or Sanity connection in Slate (app or MCP server). Scheduling the weekly run is in the Slate app only. Engineering trackers aren't connected: paste their export when shipped work isn't tracked in Slate Tasks."
metadata:
  title: "Changelog to marketing"
  category: "Product marketing and launches"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_tasks, save_task, comment_on_task, get_brand_context, list_connections, query_sanity, query_webflow, publish_sanity_document, publish_webflow_item, publish_wordpress_post, create_artifact (Slate MCP); Tasks, Brand Kit, Publishing, Schedules and Images in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/changelog-to-marketing"
  author: "Slate"
  version: "1.0.0"
---

# Changelog to marketing

Teams ship every week and announce a few times a year, so most of the work customers would value goes unnoticed. This skill makes the weekly changelog the source for all product marketing: it gathers the week's shipped work, keeps only what customers can use, picks the few highlights worth a post, writes the changelog entry in a fixed structure, and derives the social posts, in-app notes and monthly roundup from it. Drafts go to your CMS and review tasks go to the right people, so publishing is one approval, not a project. It is the structure Slate's own changelog (slatehq.com/changelog) uses.

> **Requires Slate.** This skill runs on Tasks, the Brand Kit and publishing to WordPress, Webflow or Sanity from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Write this week's changelog", "turn what we shipped into posts", "weekly product update", "what's new post", "monthly product roundup email", "set up a weekly changelog routine".
- Every week, after the team's release cutoff; monthly for the roundup.
- Not for one release's notes on their own: use `release-notes-writer`.
- Not for a full campaign around one big feature: use `feature-announcement-kit`, then `launch-plan` if it needs owners and a launch day.
- Not for publishing other content to the CMS: use `content-to-cms-publisher`.

## What you need

Required:
- **What shipped this week**: tasks in Slate marked done (and the project or tag they live under), or a pasted list of release notes, merged pull requests or tracker items.
- **Where the changelog lives**: the CMS connection and the collection, post type or document type for changelog entries.
- **Approvers**: who signs off the entry (usually a PM) and who publishes.

Ask for, or assume and state:
- **The week**: Monday to Sunday by default; the entry is named after its Monday.
- **The areas** of the product used to tag items (a closed list, such as "Reporting", "Integrations", "API", "Settings").
- **Channels**: company LinkedIn and X, in-app messages, and the roundup email cadence. Default: social per highlight, monthly email.
- **Visuals**: screenshots or short screen recordings for each highlight, or who makes them.

## Data and tools

- **In Slate:** Tasks holds shipped work when the team tracks it there, and the review and publish tasks this run creates. Brand Kit gives voice and product names. Publishing writes drafts to WordPress, Webflow or Sanity (Strapi in the app). Images (app only) makes visuals when a screenshot isn't enough; Schedules (app only) runs this every week; Artifacts keeps the week's pack.
- **With the Slate MCP server:**
  - `query_tasks` with `view: "list"`, `state: ["done"]` and the product team's `projectId` or `tagId`, then `view: "detail"` per task for its brief, comments and dates. The list has no completion-date filter: keep only tasks finished inside the week.
  - `get_brand_context` for voice and names.
  - `list_connections` with `integration_type` (`wordpress`, `webflow` or `sanity`) for the `connection_id` the publishing tools need; never guess IDs.
  - Sanity: `query_sanity` with `view: "content_types"`, then `view: "schema"` and the `document_type` for its fields and schema revision, and `view: "documents"` to read last week's entry. `publish_sanity_document` with `action: "createDocument"`, `document_type`, `schema_revision` and `field_mappings` saves a draft (`is_draft` defaults to true). Publishing it is `action: "publishDocument"` with the exact `drafts.` document ID and `expected_revision`, only after approval.
  - Webflow: `query_webflow` with `view: "sites"`, `"collections"` and `"fields"`, then `publish_webflow_item` with `action: "createPage"`, `site_id`, `collection_id` and `field_mappings`. `is_draft` defaults to true; `is_draft: false` queues the item for the next site publish, it doesn't go live at once.
  - WordPress: `publish_wordpress_post` with `action: "createPost"`, `post_title` and `content`; `post_status` defaults to draft. An `updatePost` without `post_status` turns a live post back into a draft and takes it offline, so pass `post_status: "publish"` when updating a live entry, after approval.
  - `save_task` with `title`, `brief`, `dueAt` and `assignee` for review, visual and publish tasks; `comment_on_task` with `attachments` (`type: "link"`, `url`) to attach the drafts. Task writes can be switched off for a workspace; then list the tasks in the pack instead.
  - `create_artifact` with `title` and `content_text` for the week's pack.
  - Scheduling the weekly run isn't available through MCP; use Schedules in the Slate app.
- **Without Slate:** the writing steps work from a pasted list, but collecting from tasks, saving CMS drafts and filing review tasks become manual: paste into the CMS and the team's project tool by hand.

## Procedure

1. **Set the week and the cutoff.** Name the entry after the week's Monday ("Week of <date>"); the slug is that date (`2026-11-09` style), so every entry has a stable address.
2. **Collect.** Pull done tasks from the product project or tag, plus any pasted notes. For each item record: what changed, who it affects, whether it's live for everyone, the owner, and whether a screenshot or recording exists.
3. **Filter and check.** Keep only changes customers can use now; label beta or staged items as such. Drop internal work. When an item's effect is unclear, ask its owner in a task comment instead of guessing.
4. **Triage.** *Highlights* (one to five): new capabilities or improvements most users will notice, ranked by how many users they reach and how often customers asked. *One-liners*: smaller improvements and fixes. A week with no highlights still gets a short fixes list; a week with nothing customer-facing is skipped, not padded.
5. **Write the entry** in this structure:
   - Title "Week of <date>" and a one-line intro that also serves as the meta description.
   - Per highlight: an anchor (lowercase words and hyphens, unique in the week), a title in the user's words, a label (New, Improved or Fixed), the product area from the closed list, a 2–3 sentence summary of what users can do now, one image or short video, up to four bullets, and a guide link with its label.
   - An "Improvements and fixes" list: label, area and one line each.
   Follow `release-notes-writer` for wording: no ticket IDs, the symptom for fixes, measured numbers only.
6. **Derive the marketing.** Each highlight's link is `<changelog URL>/<week>#<anchor>`, so every post points at its own item.
   - *Social:* one company post per highlight across the week (hook, what's new, visual, item link); one roundup post when there are three or more small highlights; a founder post only for the week's biggest item.
   - *In-app:* a banner or tooltip for each highlight, shown only to users who have it.
   - *Monthly roundup email:* the month's 3–6 best highlights, one or two lines each with the item link; the subject names the top one.
   - *Internal summary* for sales and support: the highlights and what to tell customers.
   - Flag any highlight that deserves a full campaign for `feature-announcement-kit`.
7. **Save drafts.** Find the connection, read the changelog type's fields, map the entry to them and create it as a draft. Record each draft's ID and preview link. Nothing goes live in this step.
8. **File the tasks.** A review task for the approver (due the next working day) with the drafts attached; a visual task for each highlight without a screenshot; a publish task for the publisher. One task per outcome, with acceptance criteria in the brief.
9. **Publish after approval.** Publish the entry, open the live page and check each anchor link, then schedule the social posts with the live links. Report what went live, where, and what is still waiting.
10. **Keep the routine.** Save the run as a recipe or schedule it weekly in the Slate app; once a month, note which highlights earned the most clicks and engagement and lead with that kind of item.

## Output

```markdown
## Changelog week: <Monday date>
Source: <tasks in <project/tag>, n items / pasted list>. Kept <n>, highlights <n>, one-liners <n>, dropped <n> (internal / not live).

### Entry
Title: Week of <date>  Slug: <yyyy-mm-dd>  Intro: <one line>
| Anchor | Title | Label | Area | Summary | Visual | Guide link |
Improvements and fixes:
- <Label> · <Area> · <one line>

### Social (item links)
| Highlight | Channel | Post | Link | Date |

### In-app
| Highlight | Type | Copy | Audience |

### Roundup email (month: <month>)
<included highlights, or "not this week">

### Drafts and tasks
| Item | Where | Draft ID / preview | Task | Owner | Due | Status |
```

## Quality checks

- Every item in the entry is live for the customers who read it, or labelled beta or rolling out.
- Anchors are unique in the week and every item link opens its item.
- Labels and areas come from the fixed lists; no new area was invented this week.
- Nothing was published or set live without the approver's explicit yes; drafts and tasks are listed with IDs.
- No ticket IDs, code names or unmeasured numbers in the entry or the posts.
- An update to a live WordPress entry kept it published instead of turning it back into a draft.

## Common mistakes

- **Copying the sprint board.** Internal refactors and half-shipped features confuse customers. Filter to what they can use.
- **Padding quiet weeks.** An empty week skipped is better than three filler items that teach people to stop reading.
- **One giant monthly post.** Small, frequent items with their own links travel further in social and sales conversations.
- **Posts that link to the changelog's top.** Link each post to its item's anchor.
- **Publishing from the agent.** The run saves drafts and files tasks; a person approves what goes live.
- **Re-guessing CMS IDs.** Look up the connection, collection and fields every time; a wrong ID writes to the wrong place.

## Related skills

- `release-notes-writer`: the wording rules for each entry.
- `feature-announcement-kit`: a full campaign for a highlight that earns one.
- `linkedin-post-writer`: longer posts about a highlight.
- `newsletter-writer`: the monthly roundup as a fuller newsletter.
- `content-to-cms-publisher`: publishing other content to the same CMS.
- `scheduled-routines`: running this every week on a schedule.
