---
name: scheduled-routines
description: "Sets up a recurring check in Slate that stays quiet unless something material changed: picks the metric and its source, records a baseline, defines what counts as a change worth an alert (thresholds, minimum volumes, comparable periods, data delays), writes a standalone instruction for every run, sets the cadence with an exact time and timezone, and sends the owner one short alert only when a threshold is crossed. Use when someone asks for a weekly check, a monitor, an alert when traffic or AI visibility drops, a routine that only pings on change, or to watch key pages, competitors, rankings or ad spend automatically. Requires Slate (slatehq.com): Schedules and Signals."
license: MIT
compatibility: "Needs Slate Schedules and Signals, which run inside the Slate app. The checks themselves can be tried through the Slate MCP server first. Without Slate, the same rules work with a cron job or scheduled agent task, a log file and an email or chat alert."
metadata:
  title: "Scheduled routines"
  category: "Marketing operations and automation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Schedules, Signals, AI Tracker, Pages, Sheets and Artifacts in the Slate app; get_visibility_report, query_pages, web_research, seo_page_audit to try a check first (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/scheduled-routines"
  author: "Slate"
  version: "1.0.0"
---

# Scheduled routines

Sets up checks that run on their own every week (or day) and say nothing unless something changed enough to act on. Each check starts from a decision ("if clicks to the pricing page drop, I'll look at the page that week"), gets a threshold with a minimum volume so small numbers don't cause false alarms, and compares complete, comparable periods. Every run writes one line to a log; an alert goes out only when a threshold is crossed, once per fact, with the number, the period and a link. A routine that pings every Monday "for visibility" gets muted within a month; this one stays useful because it's quiet.

> **Requires Slate.** This skill runs on Schedules and Signals from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Schedules and Signals aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Check this every Monday and tell me only if it changed", "alert me if organic clicks drop", "watch our competitors' pricing pages", "weekly AI visibility check", "tell me if a key page gets noindexed", "set up a routine".
- An existing routine is too noisy or missed something, and its thresholds need tuning.
- Not for a one-off look at why a number moved: use `metric-change-explainer` or `traffic-drop-diagnosis`.
- Not for a full weekly report people read every week: use `weekly-marketing-report`.
- For the analysis inside a specific monitor, pair this skill with `ai-share-of-voice-weekly`, `seo-regression-monitor`, `budget-pacing-monitor` or `competitor-pricing-tracker`; this skill sets the schedule, thresholds and alert rules.

## What you need

Required:
- **What to watch**: the metric and its scope (which pages, prompts, competitors or campaigns).
- **The owner** who gets the alert.
- **The action** the owner would take if it fires. No action means it's a report, not an alert.

Ask for, or assume and state:
- **Cadence**: default weekly. Slate needs an exact time and a timezone in IANA form (`Europe/London`, `America/New_York`), not "morning" or "CST".
- **Thresholds**: default starting points are in `references/routine-rules.md`; agree them before the first run.
- **Urgency**: act today (urgent) or can wait for the daily digest (normal). Default: normal.
- **Quiet weeks**: default no message at all.
- **Where the log lives**: default a Slate Sheet with one row per check per run.

## Data and tools

- **In Slate:** Schedules runs Cowork with a saved instruction on a cadence (hourly, daily, weekdays, weekly or monthly) at an exact time and timezone, or runs a published workflow on a schedule. Each scheduled run starts without the chat history, so the saved instruction must stand on its own. Creating a schedule asks for the user's approval. Signals sends the owner a short alert outside Slate: urgent for act-today items, normal for the daily digest; repeats of the same fact are deduplicated and the number of alerts is capped. The checks read the data a routine needs: AI Tracker (visibility, citations, sentiment), Pages (Search Console and GA4 metrics per page), web research (read a competitor's page), Page audit, Keyword Tracker, Google Ads and Bot Analytics. Keep the log in Sheets or an Artifact.
- **With the Slate MCP server:** Schedules and Signals aren't available through MCP yet; use the Slate app. You can try a check before scheduling it: `get_visibility_report` for AI visibility, `query_pages` (`view: "timeseries"`) for page metrics, `web_research` (`action: "scrape"`) for a competitor page, `seo_page_audit` for a key page.
- **Without Slate:** a cron job or scheduled agent task that runs the same instruction, a log file or sheet, and an email or chat message for alerts. The threshold, floor and de-duplication rules apply unchanged.

## Procedure

1. **Start from the decision.** For each check write one line: "If <change>, <owner> will <action>." Drop checks with no action, or move them to a monthly report.
2. **Pick the source and scope.** One routine per owner and topic, with up to about five checks. Name exact items: the 10 pages that drive signups, the 30 tracked prompts in the "pricing" topic, three competitors' pricing URLs.
3. **Set a fair comparison.** Compare complete periods of equal length (this week against last week, or against the four-week average). Allow for data delays: Search Console usually lags by a couple of days, so end the window a few days back; ad conversions arrive late; AI Tracker compares runs of the same prompt set.
4. **Set thresholds and floors** with the table in `references/routine-rules.md`. Use a relative change and a minimum volume together ("clicks down 25% or more on a page that had at least 200 clicks last week", as an example). For yes/no facts (noindex added, canonical changed, price changed, new domain cited), any change counts.
5. **Record a baseline.** Run the check once now, by hand, and write the first row of the log: date, check, item, value, threshold, status.
6. **Write the standalone instruction** with the template in the reference: what to read, where the log is, the comparison, the thresholds and floors, the de-duplication rule, what to write to the log each run, when and how to send a Signal, and "if nothing crosses a threshold, add the log rows and send nothing". Leave cadence words out of the instruction; the schedule's settings own the timing.
7. **Choose the cadence** from how fast the data changes and how fast the owner can act: key-page regressions daily, ad spend daily, traffic and AI visibility weekly, competitor pages weekly. Pick a time after the data refreshes and before the owner's working day.
8. **Test the instruction once by hand.** Confirm it reads the data, appends the log, and writes the alert text in the right format when given a recorded example that crosses a threshold. Don't send a real Signal as a test unless the user wants one.
9. **Create the schedule only after the user approves** the exact instruction, cadence, time and timezone. Report the schedule name, cadence, timezone and next run from Slate's confirmation. No confirmation means no schedule; never say it's set up without one.
10. **Review after four runs.** Count alerts sent and how many led to action. Raise a floor or threshold after false alarms; lower it after a miss the owner cared about. Note every change in the log.

## Decision rules

- **Silence is the default.** No change, no message. A monthly "still watching" line is optional and off unless asked for.
- **One alert per fact.** De-duplicate on the underlying fact (check, item, direction, period), not the wording. Don't alert again on an open issue unless it worsens by another threshold step.
- **Urgent means act before tomorrow**: a key page deindexed or returning errors, spend running far over plan, a top page gone from AI answers for the brand's own name. Everything else is normal.
- **Missing data is not zero.** If a source returns nothing, log "no data". Alert only if it happens on two runs in a row, since that usually means a broken connection.
- **Report, don't act.** A routine that publishes, edits tracked prompts or changes ads needs the user's explicit approval for that action. Prefer routines that tell a person what to do.

## Output

```markdown
## Routine: <name>
Owner: <name>. Cadence: <weekly, Monday 08:00, Europe/London>. Next run: <from Slate's confirmation>.
Log: <sheet or artifact link>

### Checks
| Check | Source | Scope | Compared with | Alert when | Floor | Urgency | Owner's action |

### Saved instruction
<the standalone text, exactly as saved>

### Alert format
<Title: what changed, where>
<Value then → now, the period, the threshold crossed>
<Likely cause if it was checked, otherwise "cause not checked">
<Link to the page or report in Slate>
```

## Quality checks

- Every check has an owner action, a threshold, a floor and a comparison period.
- The instruction reads correctly with no chat history: no "this", "the above" or "same as before".
- The instruction says what to log on quiet runs and to send nothing.
- The schedule has an exact time and an IANA timezone, and was created only after approval.
- The baseline row exists before the first scheduled run.
- Example alerts contain real values from the test, or clearly marked placeholders; nothing invented.

## Common mistakes

- **Alerting on every wiggle.** A 40% drop from 10 clicks to 6 is noise. Floors stop it.
- **Comparing incomplete periods.** Monday's partial week against last week's full one always looks like a drop.
- **Instructions that depend on the chat.** "Check the pages we discussed" fails on the first scheduled run. Name the pages.
- **Re-alerting the same problem.** Without a de-duplication rule the owner hears about one broken page every day until they mute the channel.
- **No log.** Without stored values each run can't compare with the last and nobody can tune thresholds.
- **Treating "no data" as a drop.** A disconnected source looks like a collapse; log it and check the connection.

## Related skills

- `ai-share-of-voice-weekly`: the analysis for a weekly AI visibility routine.
- `seo-regression-monitor`: what to check on key pages after each deploy.
- `budget-pacing-monitor`: daily ad spend against plan.
- `competitor-pricing-tracker`: what to record from competitors' pricing pages.
- `weekly-marketing-report`: the full report when the team wants one every week.
- `workflow-builder`: build a fixed workflow to run on a schedule instead of a saved instruction.
