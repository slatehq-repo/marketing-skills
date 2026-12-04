---
name: client-onboarding
description: "Sets up a new agency client in its own workspace during the first two weeks: the Brand Kit filled from the client's site and kickoff answers, competitors agreed, an approved AI visibility prompt set loaded and run, and dated day-zero baselines for AI visibility, organic search, key pages and conversions that every later report is measured against, plus an access checklist, measurable KPIs and a 30-60-90 plan. Use when someone says we just signed a client, onboard a new client, set up a client workspace, kickoff checklist, baseline audit for a new client, or plan the first 90 days with a client. Requires Slate (slatehq.com): a workspace per client with Brand Kit, AI Tracker, keyword and domain data."
license: MIT
compatibility: "Requires Slate (app or MCP server) and a workspace already created for the client. The client record (contract, contacts, team) is set in the Slate app's Agency view. Without Slate, the checklist and plan still work, but AI visibility has no tracker and the baseline must be built by hand from exports."
metadata:
  title: "Client onboarding"
  category: "Agency operations"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "list_workspaces, set_workspace, get_brand_context, update_brand_context, web_research, manage_topics, bulk_prompts, run_tracker, get_visibility_report, competitor_research, keyword_research, seo_page_audit, query_pages, save_task, create_artifact (Slate MCP); Agency, Brand Kit, AI Tracker, Semrush and Ahrefs, Page audit, Tasks and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/client-onboarding"
  author: "Slate"
  version: "1.0.0"
---

# Client onboarding

Turns a signed contract into a client workspace that is ready to work in and ready to be measured: brand facts the team can write from, the competitors the client agrees to be compared with, an approved set of AI prompts already running, and a dated baseline for every KPI in the scope. Generic onboarding packs stop at a kickoff agenda; the expensive mistake is reaching the first quarterly review with no "before" number. This skill fixes the baseline in week one, keeps everything in the client's own workspace, and ends with a 30-60-90 plan where the client's own actions have names and dates.

> **Requires Slate.** This skill runs on a workspace per client with its Brand Kit, AI Tracker, keyword and domain data from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "We just signed <client>", "onboard a new client", "set up <client> in Slate", "kickoff checklist", "baseline audit for a new client", "first 30 days with <client>".
- An existing client that never got a baseline, before its first monthly report or quarterly review.
- Not for the free audit sent before the deal: use `prospect-audit`.
- Not for filling every Brand Kit field in depth: use `brand-kit-setup`.
- Not for designing a large tracked prompt set: use `ai-prompt-set-builder`.
- Not for writing the scope and contract: use `sow-and-scoping`.

## What you need

Required:
- **The client** and its main domain, and the workspace created for it.
- **The signed scope**: services, deliverables, start date, term. Without it, ask for the service list and mark the plan provisional.
- **Kickoff answers or notes**: the client's goals and how they measure success, the main buyer, top products, competitors they name, markets (country and language).

Ask for, or assume and state:
- **Access already granted**: Search Console, GA4, CMS, ad accounts, CRM, call recorder.
- **Past reports** from the client or a previous agency, for history the baseline can't recover.
- **Contacts**: day-to-day contact, approver, decision maker.
- **Cadence**: default a weekly or fortnightly call, a monthly report and a quarterly review.

## Data and tools

- **In Slate:** Agency is where the client, its workspace and its record (services, contract dates, retainer, team, contacts) are created; that part is app only. Inside the client's workspace: Brand Kit for profile, ideal customer, products, audiences, competitors and voice (it holds no proof points, so keep case studies and logos in the onboarding document); AI Tracker for topics, prompts and the first run; Semrush and Ahrefs for domain authority, estimated traffic and ranking keywords; Page audit for key pages; Pages and site analytics for Search Console and GA4 once they are connected; Tasks for the checklist; Artifacts for the baseline document.
- **With the Slate MCP server:** `list_workspaces`, then `set_workspace` with the client's workspace ID; every later call reads and writes that workspace only. `get_brand_context` to see what exists, `update_brand_context` to save (a non-empty competitors list replaces the whole list). `web_research` with `action: "scrape"`, `"sitemap"` and `"google_search"`. `list_topics_prompts` (`view: "topics"`) to check for an existing set; `manage_topics` (`action: "create"`), `bulk_prompts` (`action: "upload"` with CSV text and `platforms`, then `action: "upload_status"`); `run_tracker` only after the user explicitly says to run it now. `get_visibility_report` with `view: "summary"` for the first results. `competitor_research` (`view: "overview"` and `"organic_keywords"`) and `keyword_research` (`view: "overview"`) for the search baseline; `seo_page_audit` per key page; `query_pages` with `view: "list"` and a `date_range` once Search Console and GA4 are connected; `save_task` per checklist item; `create_artifact` for the document. Creating the client, its contract, contacts and call routing isn't available through MCP: use the Slate app.
- **Without Slate:** a folder and a spreadsheet per client, a brand fact sheet, Semrush or Ahrefs for domain numbers, Search Console and GA4 exports, and AI answers captured by hand for a one-off snapshot (there is no tracker to keep it running).

## Procedure

1. **Confirm the workspace.** Read the active workspace's name and check it matches the client. If it doesn't, stop and switch. Never write a client's facts, prompts or tasks anywhere else, and never copy another client's prompts or brand facts as a starting point; the agency's own templates are fine.
2. **Read the scope.** List each contracted service and deliverable. Every item in this onboarding maps to one of them. Requests outside the scope go to "Open questions", not into the plan.
3. **Build the access checklist.** One row per system: who owns it on the client side, the access level the scope needs (the minimum), status, date requested. Access goes to named users by invitation; never ask for passwords in chat or documents.
4. **Fill the Brand Kit.** Read what exists first. Fill gaps from the homepage, product, pricing and about pages and the kickoff notes. Label each field site, kickoff or inferred, and confirm inferred fields with the client lead before saving.
5. **Agree the competitors.** Combine the competitors the client named with the sites that rank in the top 10 for three to five core keywords and the brands AI answers name for the category. Keep three to six. Send the list to the client for sign-off: every report for the next year compares against it.
6. **Load the prompt set.** For a typical retainer, 20–50 prompts in two to five topics named the way buyers talk, mostly unbranded, spread across discovery, consideration and purchase questions. Get written approval of the list first: changing prompts later breaks the trend lines. Upload, then run the tracker once the user confirms.
7. **Record the baselines, dated day zero.**
   - AI visibility: mention rate, average position, share of voice against each agreed competitor, the domains engines cite most. One run is a snapshot; where the timeline allows, take the baseline as the average of the first two to four weekly runs and say which you used.
   - Organic search: authority, estimated organic traffic and ranking keyword count (name the provider, country database and date; these are estimates), plus the top 10 ranking keywords and pages.
   - Key pages: page audit of the homepage and two or three pages that sell; the five issues that matter most.
   - Search Console and GA4, if connected: clicks, impressions and key events on tracked pages for the last 28 days and the same period a year earlier, by channel for GA4.
   - Anything not yet measurable: write "not measured" and why. Never back-fill a baseline from memory or a later month.
8. **Turn goals into KPIs.** For each goal in the client's words, one KPI with baseline, target, date and source. If a goal can't be measured with the data available, say what tracking it needs (see `tracking-plan`) rather than inventing a proxy.
9. **Write the 30-60-90 plan.** Days 1–30: access, baselines, quick fixes. Days 31–60: the first scoped deliverables shipping. Days 61–90: the first results review. Each row: deliverable from the scope, owner (agency or client, by name), due date, dependency. Client-owned items (approvals, assets, access, subject-matter time) are listed as plainly as the agency's.
10. **Set the cadence.** Call rhythm, monthly report date, quarterly review month, escalation contacts on both sides. If the agency records client calls, confirm the client knows and agrees.
11. **Save.** The onboarding document in the client's workspace, one task per open checklist item, and the client record (contract dates, contacts, services) completed in the app.

## Output

One onboarding document per client, saved in that client's workspace.

```markdown
## Onboarding: <client>, started <date>
Workspace: <name>. Scope: <services>. Term: <start> to <end>. Prepared <date>.

### Baseline (day zero: <date or date range>)
| Area | Metric | Value | Source | Pulled | Notes |

### Goals and KPIs
| Goal (client's words) | KPI | Baseline | Target | By | Source |

### Tracking set
Topics: <n>. Prompts: <n>. Platforms: <list>. Competitors: <list>.
Approved by <name> on <date>.

### Access checklist
| System | Client owner | Access needed | Status | Requested |

### 30-60-90 plan
| Window | Deliverable | Owner | Due | Depends on |

### Cadence and contacts
### Open questions
```

## Quality checks

- Every write went to the client's own workspace; nothing from another client was copied in.
- Every baseline value has a source, a pull date and, for estimates, the provider and country database.
- "Not measured" appears wherever data was missing; no value was estimated to fill a gap.
- Competitors and the prompt list were approved by the client, with name and date recorded.
- Each KPI has a baseline, a target, a date and a source.
- Every plan item maps to a contracted deliverable, and client-owned items have a named owner.
- No credentials appear anywhere in the document or tasks.

## Common mistakes

- **Starting work before the baseline.** Quick fixes shipped in week one erase the "before" picture. Record first, then fix.
- **Unapproved prompts and competitors.** A set the client never agreed to will be disputed at the first report.
- **Treating one AI run as the baseline** without saying so. Answers vary from run to run; label a single run as a snapshot.
- **Promising outcomes in the plan.** Commit to deliverables and dates; outcomes are targets with assumptions.
- **Mixing clients.** Reusing another client's prompts or facts leaks data and skews tracking.
- **Leaving the client's actions vague.** "Client to provide assets" with no name or date is how month two slips.

## Related skills

- `brand-kit-setup`: fill every Brand Kit field in depth.
- `ai-prompt-set-builder`: design a larger tracked prompt set by persona and buying stage.
- `sow-and-scoping`: the scope this onboarding works from.
- `tracking-plan`: when a goal can't be measured yet.
- `client-monthly-report`: the first report, measured against this baseline.
- `client-qbr-deck`: the quarterly review that compares results with day zero.
