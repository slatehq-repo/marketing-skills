---
name: ai-share-of-voice-weekly
description: "Writes a short weekly AI share-of-voice update: this week against last for the brand and each competitor, the platform that moved most, the buyer questions newly won and lost, new domains the engines cite, and at most one alert when a change clears the noise thresholds. Use when someone asks for a weekly AI visibility check, a Monday AI share-of-voice update, AI search alerts, did anything change in ChatGPT this week, or a recurring AEO pulse. Requires Slate (slatehq.com): AI Tracker data on mentions, share of voice and citations."
license: MIT
compatibility: "Requires AI Tracker data from Slate (app or MCP server). Runs every week from Schedules in the Slate app, or from any scheduler that can start an agent with the Slate MCP server connected."
metadata:
  title: "AI share of voice weekly"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_visibility_report, list_topics_prompts, query_prompt_analysis, query_citations, create_artifact, query_artifacts (Slate MCP); AI Tracker and Schedules in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-share-of-voice-weekly"
  author: "Slate"
  version: "1.0.0"
---

# AI share of voice weekly

A five-minute Monday read on AI visibility: what moved in share of voice since last week, which buyer questions were newly won or lost, which new sources the engines started citing, and whether anything needs action. Weekly AI numbers are noisy, so the update stays quiet unless a change is large, backed by enough answers and not just a platform-wide swing. Then it raises one alert with its likely cause, not ten warnings.

> **Requires Slate.** This skill runs on AI Tracker data (mentions, share of voice, per-prompt results and citations, week by week) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Weekly AI visibility update", "Monday share-of-voice check", "AI search alerts", "did anything change in ChatGPT this week", "set up a weekly AEO pulse".
- Every week once AI Tracker has at least two weeks of answers.
- Not for the monthly or quarterly report with full analysis: use `ai-visibility-report`.
- Not for explaining why a competitor jumped: use `ai-competitor-visibility-teardown`.
- Not for the whole marketing week across channels: use `weekly-marketing-report`.

## What you need

Required:
- **AI Tracker prompts that run at least weekly.** Prompts scheduled monthly leave most weeks empty; say so and suggest a weekly schedule.

Ask for, or assume and state:
- **Competitors to watch**: default the three with the highest share of voice in Brand Kit's set.
- **Week**: default the last full Monday-to-Sunday week against the one before.
- **Where the update goes**: chat, a saved document, or the team's channel.
- **Thresholds**: the defaults under Decision rules, unless the team set its own.

## Data and tools

- **In Slate:** AI Tracker gives share of voice, mention rate, average position and visibility for the brand and competitors over any window with change against the previous one, each prompt's mentions with its change, and cited domains with their change. Schedules (in the app only) can run this check every Monday and deliver the update.
- **With the Slate MCP server:**
  - `get_visibility_report` with `view: "both"`, `from` and `to` for the week (or `dateRange: 7`), `bucket: "day"`: brand KPIs with change against the previous week, the entity table, platform stats, daily points. Call it again for the previous week: the entity table has no change column, so competitors' changes come from the two weeks side by side.
  - `list_topics_prompts` with `view: "prompts"`, the same window, `isActive: true`, `size: 100` (page through if needed): each prompt's mentions and owned citations with their change.
  - `query_prompt_analysis` with `view: "breakdown"`, `groupBy: "buyingStage"`, `compare: "previous"`.
  - `query_citations` with `view: "domains"` for the week, then `category: "NOT_MENTIONED"` for new third-party sources.
  - `create_artifact` to save the week's update; `query_artifacts` to find last week's, so an alert isn't repeated as new.
- **Running it weekly without Slate's scheduler:** Schedules isn't available through the MCP server. Use the scheduler of the agent you run (a scheduled task or a cron job that starts the agent with this skill and the Slate MCP server connected), or a weekly calendar reminder to ask for it. The tracker keeps collecting answers on its own schedule either way; only the read needs a trigger.
- **Without Slate:** no comparable data. A weekly manual check is too small a sample to show movement.

## Procedure

1. **Fix the window.** Last full week against the week before, with the same `from` and `to` in every call.
2. **Check tracker health.** Answers this week and last, per platform. If answers fell by more than 30% (failed runs, paused prompts, a platform outage), lead with that: the week's changes aren't reliable.
3. **Build the scoreboard.** Brand and watched competitors: share of voice, mention rate, average position, each with its change in points.
4. **Find the platform mover.** The platform where the brand's visibility changed most, and whether competitors moved the same way there.
5. **List prompts newly won and lost.** Newly won: named in 2 or more answers this week and none last week. Newly lost: named in 2 or more answers last week and none this week. Up to five each, Purchase and Consideration first.
6. **Read the stages.** Mention rate by buying stage with its change. When a change is withheld, give the reason instead of computing one.
7. **Spot new sources.** Up to five domains cited this week that weren't cited last week, marking those that don't mention the brand.
8. **Decide on the alert** with the rules below. One alert at most: the one with the most at stake.
9. **Write and save the update.** Under 250 words plus the scoreboard. If an alert fired, name the likely cause from the evidence (a new cited page, a competitor's page, one platform) and the skill to run next.

## Decision rules

Raise an alert only when at least one of these holds:
- The brand's share of voice moved 5 points or more, with 50 or more answers in each week.
- The brand dropped out of 3 or more Consideration or Purchase prompts it held last week.
- A competitor gained 5 points or more and moved above the brand.
- Answers collapsed by more than 30%: a tracking problem to fix before anything else.

Don't alert when:
- Every tracked brand moved the same direction by a similar amount: the platform changed how many brands it names. Note it in one line.
- The same alert fired last week: say "continuing, week 2" in the update instead.
- The slice has fewer than 20 answers: report the number as weak evidence.

Prefer a four-week rolling view for trend statements; single weeks swing.

## Output

```markdown
## AI share of voice, week of <date> vs <date>
Answers: <n> this week, <n> last week (<platforms>). Tracker health: <ok / issue>.

| Brand | Share of voice | Change | Mention rate | Avg position |

Platform mover: <platform>, <change>, <same for competitors? yes/no>.
Newly won: <prompt> (<stage>), … | Newly lost: <prompt> (<stage>), …
New sources cited: <domain> (mentions us: yes/no), …

**Alert:** <none> or <one sentence: what moved, how much, the likely cause, the next step>
```

## Quality checks

- Both weeks use the same window length, prompt set and platforms; any difference is stated.
- Every change shows its size in points and the answers behind it.
- Newly won and lost prompts meet the 2-answer rule; nothing rests on a single answer.
- At most one alert, and it states why it cleared the thresholds.
- Last week's update was checked so a continuing issue isn't reported as new.

## Common mistakes

- **Alerting on noise.** A 2-point swing on 30 answers is not news.
- **Missing platform-wide shifts.** When every brand drops, the engine changed, not the market.
- **A wall of numbers.** The weekly is a pulse. Detail belongs in the monthly report.
- **Ignoring tracker health.** Failed runs look like lost visibility.
- **New alert every week for the same problem.** Track it as continuing until it clears.

## Related skills

- `ai-visibility-report`: the full monthly read with lost-prompt analysis.
- `ai-competitor-visibility-teardown`: when the alert is a competitor's rise.
- `ai-citation-gap-finder`: when the alert is a new source that doesn't mention you.
- `scheduled-routines`: set up recurring runs like this one.
- `weekly-marketing-report`: fold this pulse into the team's weekly.
