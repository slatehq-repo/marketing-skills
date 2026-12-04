---
name: buying-signals-monitor
description: "Watches a list of target accounts for events that make a purchase more likely now: hiring for the roles that buy or use your product, a new leader in the buying team, funding, expansion into a new market, launches, stated tool changes, and first-party activity such as a signup from the account. Each signal is captured with its date, source link and the quoted line that proves it, checked against guards (right company, dated, not a recycled post), scored by strength and freshness, and compared with the last run, so sales gets a short weekly list of accounts to contact now, the reason, and the angle. Use when someone asks to monitor target accounts, track buying signals or trigger events, find which accounts are in market, alert sales when a target account hires or raises money, or set up weekly account signals. Requires Slate (slatehq.com): web research of careers pages and company news, Sheets and saved snapshots, and Schedules and Signals for the weekly run."
license: MIT
compatibility: "Requires Slate: web research of careers pages, the job boards companies publish and company news (app or MCP server), Sheets and Artifacts for the account list and the last run; HubSpot sync, Schedules and Signals in the Slate app. Job-board aggregators, LinkedIn, a news feed and third-party intent data are not in Slate yet."
metadata:
  title: "Buying signals monitor"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, create_artifact, query_artifacts (Slate MCP); Web research, Brand Kit, Sheets, HubSpot sync, Artifacts, Schedules and Signals in the Slate app. Job boards and Google News data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/buying-signals-monitor"
  author: "Slate"
  version: "1.0.0"
---

# Buying signals monitor

Turns "reach accounts when they need us" into a weekly list a rep can act on: which target accounts changed this week in a way that makes your product more relevant, the proof, and what to say. It reads each account's careers page and job board, its newsroom and the news, and your CRM for first-party activity, keeps only signals that are dated, explicit and about the right company, and scores them by strength and freshness. A generic prompt calls any growing company "in market"; this skill ignores general hiring, rejects undated and recycled posts, flags negative signals such as layoffs, and reports sources it couldn't read as "not checked", never as "no signal".

> **Requires Slate.** This skill runs on web research of careers pages and company news, Sheets for your account list and saved snapshots of the last run from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Monitor our target accounts", "buying signals for our ABM list", "trigger events", "which accounts are in market?", "tell me when a target account hires a head of content", "alert sales when an account raises money", "weekly account signals".
- Weekly for tier 1 accounts, monthly for tier 2 and 3.
- Not for what competitors' job posts reveal: use `competitor-hiring-signals`.
- Not for building or tiering the account list: use `abm-target-list`.
- Not for a personal first line per prospect: use `personalization-at-scale`.
- Not for a deep brief on one account before a call: use `account-research-brief`.

## What you need

Required:
- **Target accounts**: company names and domains, with tier and owner. Up to about 200 accounts a week; split larger lists by tier and cadence.
- **Why you get bought**: the roles that buy and use your product, and the situations that create the need. Default to Brand Kit's ICP.

Ask for, or assume and state:
- **Signals to watch**: default to the catalogue in `references/signal-catalogue.md`, cut to the 4–8 that fit your product, each with one line on why it creates a need.
- **Exclusions**: customers and open deals (route to the account owner instead), competitors and partners.
- **Cadence and alerts**: default weekly on Monday morning, alert the owner only when an account moves to "act now".
- **Last run**: the saved snapshot, if one exists. Without it, this run is the baseline.

## Data and tools

- **In Slate:** Web research reads each account's careers page and the public job board behind it, its newsroom and blog, and runs Google searches for news (funding, leadership, launches, expansion). HubSpot sync (app only) adds first-party signals: new contacts from a target account's company, with their create dates and original source (often a signup, a form or a demo request). Brand Kit gives the ICP and buyer roles. Sheets hold the account list, with an AI column per signal type when the list is over about 30 accounts. Artifacts keep each run's signals, so the next run reports only what's new. Schedules (app only) rerun the monitor weekly; Signals (app only) send the owner a short alert only when an account crosses into "act now". Not in Slate yet: job-board aggregators (LinkedIn Jobs, Indeed), LinkedIn posts and job changes, a news feed, third-party intent data and website visitor identification.
- **With the Slate MCP server:** `get_brand_context` for the ICP and roles. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "list every open role: title, team, location, posted date, URL" on a careers page or job board; `action: "scrape"` with `extract_mode: "markdown"` on a newsroom; `action: "google_search"` with a `query` such as `"<company>" funding` or `"<company>" appoints`. `import_csv_to_sheet`, `manage_sheet_columns`, `execute_sheet` and `get_sheet_rows` to run a long list. `create_artifact` to save the snapshot and `query_artifacts` to find the last one. HubSpot data, Schedules and Signals are in the app only.
- **Without Slate:** the agent's web search and fetch on the same pages; the public job-board feeds listed in the reference; a job-board scraper or the platforms' APIs for LinkedIn Jobs and Indeed; news alerts pasted in; a CRM export of new contacts by company domain. Run it from a reminder or cron job.

## Procedure

1. **Pick the signals.** For each, write why it creates a need for your product, its strength (strong, medium, weak) and its freshness window, from `references/signal-catalogue.md`. If you have won deals, check the last ten: which signals came before them? Raise those, drop the ones that never did.
2. **Prepare the accounts.** Remove exclusions and say how many. For each account, find the careers source (careers page and its job board) and newsroom once and store the URLs, so later runs don't search again.
3. **Capture.** Per account: every open role (title, team, location, posted date, URL); news since the last run from two or three Google searches (name plus funding or raises; plus appoints, hires or joins; plus launches, expands or acquires); new CRM contacts from the domain. Record what failed to load.
4. **Qualify each candidate** with the guards in the reference: right company, dated inside its window, explicit (quote the line), new since the last run (not an evergreen or reposted role), and the account is the buyer (not a recruiter for an unnamed client). Failing one guard sends it to "to check", never to the score.
5. **Score.** Signal points = strength (strong 3, medium 2, weak 1) times freshness (1 in the first half of its window, 0.5 in the second half). Account score = its two highest signals added. Act now: 3 or more. Watch: 1.5 to 2.9. Below that, no action. Score negative signals (layoffs, hiring freeze, pending acquisition, your champion leaving) separately as "pause or change approach".
6. **Compare with the last run.** Report new signals, accounts that moved up or down, and signals that expired. If more than one account in five is "act now", the thresholds are too loose: raise them.
7. **Write the reason to reach out** for each act-now account: the signal the buyer can verify, why it matters to them, a one-line angle, the role to contact, and the owner. Say only what the public signal supports.
8. **Route.** Act-now accounts go to their owner; customers and open deals go to the account owner as account news, never into outbound.
9. **Save and schedule.** Save the run with its date as the next baseline; set the weekly run and the alert rule.

## Output

```markdown
## Buying signals: <account list>, week of <date>
Accounts checked: <n> of <n>. Sources: careers pages, job boards, newsrooms, Google search, CRM. Last run: <date or "baseline">.

### Act now
| Account | Tier | Owner | Signals (type, date, link) | Quoted line | Score | Why it matters | Angle | Contact role |

### Watch
| Account | Signal | Date | Link | Score | What would move it up |

### Pause or change approach
| Account | Negative signal | Date | Link | Suggested change |

### To check
| Account | Candidate | Why it failed a guard |

### Coverage
Sources that failed, accounts not checked, signal types not watched (job-board aggregators, LinkedIn, intent data).
```

## Quality checks

- Every signal has a source link, an event date and a quoted line; nothing undated is scored.
- Every act-now account has at least one signal inside its freshness window and passed every guard.
- Signals already reported in the last run are not reported as new.
- Failed sources are listed as not checked; no account is reported "quiet" when its sources didn't load.
- Customers, open deals, competitors and partners are not in the outbound lists.
- Each angle says only what the public signal supports.

## Common mistakes

- **Any hiring counted as intent.** Ten engineering roles say little to a marketing tool. Count only roles that buy, use or create the need for your product.
- **Old news as new.** A funding round from eight months ago isn't a trigger. Enforce the window.
- **Homonyms.** Two companies share a name; the news is about the other one. Match on domain or unmistakable context.
- **"Congrats on the raise."** Buyers get dozens. Say what the event changes for them and why that relates to you.
- **Ignoring negative signals.** Outreach the week of a layoff damages the account. Flag and pause.
- **Alert fatigue.** If every account is "act now", nobody acts. Keep the list short and raise the bar.
- **One role in eight cities as eight signals.** Count roles, not postings.

## Related skills

- `abm-target-list`: build and tier the accounts this monitors.
- `lead-enrichment`: add the company facts that make signals easier to judge.
- `personalization-at-scale`: turn a signal into a first line per prospect.
- `cold-email-sequence`: write the outreach for act-now accounts.
- `linkedin-outreach-campaign`: run the outreach on LinkedIn.
- `competitor-hiring-signals`: the same reading, pointed at competitors.
- `scheduled-routines`: run this weekly and report only when something changed.
