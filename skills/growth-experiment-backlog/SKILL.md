---
name: growth-experiment-backlog
description: "Builds and keeps a scored backlog of growth experiments: ideas gathered from funnel data, customer evidence and past tests, each written as a falsifiable hypothesis with a primary metric, a guardrail and the smallest effect worth detecting, checked for testability at current traffic, scored with calibrated ICE or RICE, sorted into test, just ship or research first, sequenced into a quarter, and updated as results come in. Use when someone asks for a growth backlog, experiment ideas ranked, ICE or RICE scoring, what to test next, a testing roadmap, an experiment tracker or a weekly growth meeting format."
license: MIT
compatibility: "Any AI agent. Funnel numbers per step (visitors, signups, activated, paid) for the last 4–8 weeks make the testability check and the reach scores real; without them the backlog is built and those columns are marked as estimates."
metadata:
  title: "Growth experiment backlog"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "query_pages, mind_grep, mind_read, create_sheet, edit_sheet_rows, get_sheet_rows, save_task (Slate MCP); Pages and site analytics, Brain, Calls, Sheets and Tasks in the Slate app"
  homepage: "https://slatehq.com/skills/growth-experiment-backlog"
  author: "Slate"
  version: "1.0.0"
---

# Growth experiment backlog

Turns a pile of growth ideas into a ranked list the team can run from, week after week. Each idea becomes a hypothesis tied to evidence and one metric, gets a testability check against real traffic (many ideas can't reach significance in a reasonable time on a small funnel), and is scored on a scale anchored with definitions so two people give similar scores. Ideas that don't need a test are shipped, ideas that need understanding go to research, and results feed back into the scores. A useful backlog is short at the top and honest about why everything else waits.

## When to use

- "Build a growth backlog", "rank our experiment ideas", "ICE or RICE score these", "what should we test next", "testing roadmap for the quarter", "set up an experiment tracker", "run a weekly growth meeting".
- A new growth team or quarter, a funnel stuck at one step, or a backlog that has grown to 100 unranked ideas.
- Not for brainstorming marketing ideas without ranking them: use `marketing-ideas`.
- Not for designing one test in detail (sample size, run time, variants): use `ab-test-designer`.
- Not for reading a finished test: use `experiment-results-readout`.
- Not for choosing the north-star metric and team goals: use `marketing-okrs-kpis`.

## What you need

Required:
- **The goal metric** for this backlog (signups, activated accounts, paid conversions, revenue per visitor) and its current baseline.
- **Funnel counts** per step for the last 4–8 weeks: visitors, signups, activated, paid, by main page or flow where possible.
- **Capacity**: how many experiments the team can design, build and analyse per month, and the hours available from engineering, design and copy.

Ask for, or assume and state:
- **Past experiments** and their results, including losers.
- **Customer evidence**: call notes, survey answers, reviews, support themes.
- **Constraints**: brand or legal limits, areas that are off-limits (pricing, for example), tooling for tests.
- **Existing idea lists** from the team, in any form.

## Data and tools

- **In Slate:** Pages and site analytics gives visitors, GA4 key events and traffic by channel per page, which supplies baselines and reach. Brain holds past decisions and experiment results. Calls (app only) show the friction customers describe in their own words. Sheets holds the backlog; Tasks tracks experiments in flight.
- **With the Slate MCP server:** `query_pages` with `view: "list"` for traffic and key events per page and `view: "timeseries"` for one page's trend; `mind_grep` and `mind_read` to find earlier experiments and decisions; `create_sheet`, `edit_sheet_rows` and `get_sheet_rows` for the backlog; `save_task` for each experiment that moves to Ready.
- **Without Slate:** a GA4 or product analytics export for funnel counts, the team's experiment log, and a spreadsheet or the team's project tool.

## Procedure

1. **Fix the target and find the constraint.** Write the goal metric and its baseline. Map the funnel with counts and step conversion. Start where the most qualified people are lost in absolute numbers, not where the percentage looks worst (for example, losing 4,000 people at a step that converts 60% matters more than losing 40 at one that converts 10%).
2. **Collect ideas with their evidence.** Pull from funnel data (where people drop), customer research, past experiments (follow-ups to winners, losers worth retrying another way), competitor observations and the team. Tag each idea with its source. An idea with no evidence can stay, but its confidence score is capped at 3 of 10.
3. **Write each idea as a hypothesis.** "Because we saw <evidence>, we believe <change> for <audience> will move <primary metric> from <baseline> by at least <smallest effect worth acting on>, because <mechanism>." Add a guardrail metric (one that must not get worse, such as activation or refunds), the funnel step and the page or flow. Merge duplicates.
4. **Check testability.** For an A/B test on a conversion rate, the visitors needed per variant are roughly 16 × p × (1 − p) ÷ d², where p is the baseline rate and d the absolute change you want to detect (80% power, 5% significance). Divide by weekly traffic to the step. If it needs more than about six weeks, the idea is not testable as written: make the change bigger, test on a higher-traffic step, or choose a metric closer to the change. Use `ab-test-designer` for the exact plan.
5. **Sort by type.** *Test*: uncertain effect, enough traffic, real downside if wrong. *Just ship*: a clear fix with little risk (broken link, wrong price on a page, a confusing error message); ship it and watch the metric. *Research first*: the problem itself is unclear; run interviews, a survey or session reviews. *Not now*: can't be tested and too risky to ship blind.
6. **Score with anchored scales.** Use ICE (impact, confidence, ease, each 1–10) for small teams; use RICE (reach × impact × confidence ÷ effort) when ideas reach very different numbers of people. Anchor the scales in writing: impact 3 = the smallest effect worth acting on, 10 = a step change in the goal metric; confidence 1–3 = opinion, 4–6 = one evidence source, 7–10 = several sources or a past test; ease and effort in person-days including analysis. Reach comes from the funnel counts, not guesses. Two people score independently; discuss any gap over three points.
7. **Shape the top of the list.** Take the top ideas by score, then check: no two tests on the same page or audience at once (they contaminate each other), a mix of quick tests and one or two larger bets, and every top idea has an owner. Sequence the quarter by capacity; anything that can't start this quarter stays in the backlog, unscheduled.
8. **Run the cadence.** A weekly 30-minute meeting: finished tests and their readouts, what launched, what's next, new ideas triaged into the backlog. Status per idea: Idea, Ready (hypothesis and design done), Running, Analysing, then Shipped, Iterate or Killed. Record the learning with every result, including flat ones.
9. **Rescore after results.** A result changes the confidence of related ideas: raise ideas that share a winning mechanism, lower those that rely on a disproven one. Once a month, archive ideas idle for 90 days that score below the median, with the reason kept.

## Output

A backlog sheet plus a one-page summary.

```markdown
## Growth backlog: <product>, <quarter>
Goal metric: <metric>, baseline <value> (<source>, <dates>). Constraint step: <step>.
Scoring: <ICE/RICE>, scales anchored as in the sheet header.

### Next up (top 5)
| ID | Hypothesis (short) | Type | Score | Weeks to result | Owner | Start |

### This quarter
| Week | Experiments running | Shipped fixes | Research |

### Just ship
- <fix>: <evidence>, <owner>

### Learnings since last review
- <ID>: <result>, <what it changes in the backlog>
```

Backlog columns: ID, hypothesis, evidence source, funnel step, page or flow, primary metric, guardrail, baseline, smallest effect, reach per month, weeks to result, type, impact, confidence, ease (or reach and effort), score, status, owner, start date, result, learning, related IDs.

## Quality checks

- Every idea has a source tag; confidence above 3 has evidence behind it.
- Every Test item has a baseline, a smallest effect and a weeks-to-result figure from real traffic, or is marked as an estimate.
- Scales are written in the sheet header so new scorers use the same anchors.
- No two running tests share a page or audience.
- Every finished experiment has a learning recorded, including flat and losing ones.
- The top five each have an owner and a start week.

## Common mistakes

- **Scoring by gut.** Unanchored 1–10 scores reflect who argues loudest; write the anchors down.
- **Ignoring traffic.** Testing a button colour on a page with 500 visits a month never reaches a result; ship it or skip it.
- **Testing what should just ship.** A broken form needs fixing, not a test.
- **Too many tests on one page.** Overlapping tests make every result unreadable.
- **Forgetting losers.** Unrecorded failures get proposed again next quarter.
- **Confidence inflation.** "Users want this" without a source is opinion; cap it.
- **A backlog with no pruning.** Hundreds of stale ideas hide the ten that matter.

## Related skills

- `marketing-ideas`: generate ideas to feed the backlog.
- `ab-test-designer`: design the test for an idea that reaches Ready.
- `experiment-results-readout`: read a finished test and record the learning.
- `funnel-analysis`: find where people drop before writing hypotheses.
- `page-cro-audit`: turn one page's problems into backlog items.
- `marketing-okrs-kpis`: set the goal metric the backlog serves.
