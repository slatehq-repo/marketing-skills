---
name: attribution-analysis
description: "Shows which channels start and which close signups and deals: first touch and last touch side by side for every conversion, counted once from the CRM, with UTMs captured at signup mapped to channels, unknown and direct kept as their own rows, a self-reported source next to the click data, deal lag from first touch, and the tracking gaps that limit the read. Use when someone asks for attribution, first touch vs last touch, which channels drive signups or pipeline, where deals come from, marketing-sourced pipeline, whether AI assistants or content bring customers, or why GA4, the ad platforms and the CRM disagree. Requires Slate (slatehq.com): HubSpot contacts and deals with GA4 key events by channel."
license: MIT
compatibility: "Needs CRM contacts and deals with first and latest source fields, plus GA4 key events by channel. Built into Slate (HubSpot sync in the Slate app; GA4 also through the MCP server). Without Slate, the same method runs on a CRM export and a GA4 exploration."
metadata:
  title: "Attribution analysis"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "HubSpot sync and Pages and site analytics in the Slate app; query_pages (Slate MCP) for GA4 key events by channel"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/attribution-analysis"
  author: "Slate"
  version: "1.0.0"
---

# Attribution analysis

Answers "where do our signups and deals come from?" without letting every tool claim the same customer. It counts each conversion once, from the CRM, then shows for each one the channel that first brought the person and the channel that brought them back to convert, side by side. The gap between the two columns is the finding: which channels open relationships and which close them. Unknown and direct stay as their own rows instead of being spread around, and what people say brought them sits next to what the clicks say.

> **Requires Slate.** This skill runs on CRM contacts and deals from HubSpot, with GA4 key events by channel, from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (CRM data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Attribution report", "first touch vs last touch", "which channels drive signups", "where does pipeline come from", "marketing-sourced pipeline", "do AI assistants bring customers", "why do GA4 and HubSpot disagree".
- A quarterly budget discussion, a board question about channel return, or after fixing UTM capture.
- Not for whether a channel causes conversions that wouldn't happen anyway: use `incrementality-test`.
- Not for which pages convert: use `content-roi-report`.
- Not for AI assistant referrals on their own: use `ai-referral-traffic-report`.
- Not for fixing how UTMs and first touch are captured: use `tracking-plan` and `utm-governance`.

## What you need

Required:
- **The conversions and period**: signups, demo requests, deals created, closed-won, by conversion date.
- **Where first and latest touch live in the CRM**: HubSpot's original source and latest source fields, first page seen, or custom fields filled with UTMs captured at signup.

Ask for, or assume and state:
- **How capture works**: whether the site stores the first touch once and the latest touch separately, and passes both to the app and CRM at signup. If nobody knows, run the health check in step 2 and let the data answer.
- **A self-reported field** ("How did you hear about us?"), if the signup or demo form has one.
- **The channel list** the team reports on. Default: paid search (branded and non-branded apart), paid social, organic search, AI assistants, email, organic social, referral and partners, events, direct, unknown.
- **Sales cycle length**, to set the lookback for deals. Default: 90 days for self-serve, 180 for mid-market, 365 for enterprise.

## Data and tools

- **In Slate:** HubSpot sync gives contacts, companies, deals and pipeline. Before starting, check that the contact fields this needs (original and latest source, UTM fields, create date) come through with the synced contacts; if they don't, ask for a CRM export of them. Pages and site analytics gives GA4 key events counted by the landing page of the session and split by channel group and source/medium, a session-level view that sits beside the CRM's person-level one.
- **With the Slate MCP server:** CRM data isn't available through MCP; use the Slate app or a CRM export. `query_pages` with `view: "list"`, a `date_range`, `filters.channel_group` (for example `["Organic Search"]`) or `filters.source_medium`, and `sort: {field: "key_events.<event_name>"}` shows which channels and landing pages sessions with a key event came from. That is session source, closer to last touch, and covers tracked pages only.
- **Without Slate:** a CRM export of contacts (first source, latest source, UTM fields, first page seen, create date, lifecycle dates) and deals (amount, stage, create and close dates, associated contacts), plus a GA4 exploration with first user source/medium and session source/medium for the key event.

## Procedure

1. **Count once, from one system.** The CRM (or the product database) defines how many signups and deals there were. GA4 and ad platforms only help explain them. De-duplicate by contact and deal ID. Never add platform-reported conversions together.
2. **Check tracking health before reading anything.** For the period: share of conversions with any first-touch value; share labelled direct or unknown; share of paid conversions carrying a click ID or UTM; sources that are your own domain, a login provider or a payment page (these are capture bugs, not channels). Under 70% known first touch: the read is weak, say so in the summary. Under 50%: report the gaps and the fixes, and hold the channel conclusions.
3. **Map raw values to channels** with one table: source, medium, referrer and click ID to channel. AI assistants from referrers such as chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai, counted as a floor because many assistant visits arrive with no referrer. Branded and non-branded paid search apart.
4. **Build first touch against last touch.** Per channel: conversions by first touch, by last touch, share of each, and the difference in points. A channel 5 or more points higher on first touch is an opener; 5 or more higher on last touch is a closer; otherwise both. Keep direct and unknown as rows; never redistribute them.
5. **Attribute deals through people.** A deal takes the first touch of its earliest associated contact (or the account's first contact) with that touch's date. Report the median and 80th-percentile days from first touch to deal created. Deals created this quarter come from touches months ago, so recent periods always look short on pipeline: say how many days of lag the window can't yet show.
6. **Put self-reported source next to the clicks.** Never merge them. Where they disagree (people say "podcast" or "a friend" while clicks say direct), list the counts: that is word of mouth and dark social the clicks can't see.
7. **Compare with GA4 where useful.** GA4's session-level channel for key events should roughly match last touch. A big gap usually means signups happen on another domain without cross-domain setup, or consent blocks GA4 for part of the audience.
8. **State the limits.** Attribution shows which channels were present before a conversion, not which caused it. For "what would we lose if we cut this?", plan an `incrementality-test`.
9. **List the fixes.** Each tracking gap found in step 2 with its effect and the fix.

## Output

```markdown
## Attribution: <conversion>, <period>, counted from <CRM>
Lookback for deals: <days>. Known first touch: <n>% of conversions.

<3-sentence summary: top openers, top closers, the biggest caveat>

### Tracking health
| Check | Value | Threshold | Status |

### First touch vs last touch
| Channel | First touch | Share | Last touch | Share | Difference (pts) | Role |

### Deals and pipeline by first-touch channel
| Channel | Deals | Pipeline value | Closed-won | Median days first touch → deal |

### Self-reported vs click data
| Self-reported answer | Conversions | Click-data channel for the same people |

### Limits and fixes
- <gap>: <effect on the numbers>; fix: <...>
```

## Quality checks

- Conversions are counted once from the CRM; no platform numbers are summed.
- Known first touch is stated, and the conclusions are weakened or held if it is low.
- Direct and unknown appear as rows, not spread across channels.
- Own domain, login and payment hosts never appear as channels.
- Deals carry first-touch dates, and the lag the window can't show is stated.
- The report says attribution is association, not cause.

## Common mistakes

- **Summing platform claims.** Google Ads, Meta and LinkedIn each count the same signup. The CRM counts it once.
- **First touch overwritten.** If the stored source updates on every visit, "first touch" is really latest touch. Check how capture works before trusting the column.
- **Losing the source between site and app.** A marketing site and an app on different domains drop UTMs unless the signup link carries them; the result is a wall of "direct".
- **Spreading direct across channels.** It hides how much you don't know. Report it.
- **Reading recent pipeline as a decline.** Deals lag first touch by weeks or months; the last months always look thin.
- **One model as truth.** First touch flatters awareness channels, last touch flatters search and retargeting. Show both.

## Related skills

- `incrementality-test`: whether a channel causes conversions, not just appears before them.
- `tracking-plan`: store first and latest touch correctly and pass them to the CRM.
- `utm-governance`: consistent tags so channels map cleanly.
- `content-roi-report`: which pages start the sessions that convert.
- `ai-referral-traffic-report`: AI assistant visits and conversions in detail.
- `marketing-pipeline-report`: pipeline by source for the sales and marketing meeting.
