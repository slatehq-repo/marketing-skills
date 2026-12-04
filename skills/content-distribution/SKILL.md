---
name: content-distribution
description: "Plans how a finished piece reaches its audience: scores owned, earned and paid channels by whether the audience actually consumes this kind of content there, matches the format to each channel, sets a launch sequence and a sustaining cadence the team can hold, writes channel-native copy ready to post, and ships a checklist that doubles as the results log. Use when someone asks to distribute, promote or amplify content, for a launch plan for a report or guide, where to post something, a LinkedIn rollout, syndication, or why content gets so little reach."
license: MIT
compatibility: "Any AI agent. Past engagement and traffic by channel (GA4, social analytics, newsletter reports) sharpen the channel scores; without them the plan starts from audience defaults marked as hypotheses to test."
metadata:
  title: "Content distribution"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, create_artifact, save_task (Slate MCP); Brand Kit, Pages and site analytics, Web research, Outreach, Images, Short video and Tasks in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-distribution"
  author: "Slate"
  version: "1.0.0"
---

# Content distribution

Turns "we published it" into a plan for getting it read: the few channels where this audience actually consumes this kind of content, the right format for each, a launch sequence, copy written for each channel, and a checklist with owners and dates that becomes the results log. The discipline is not to post more; it is to post where it fits, in the form that channel rewards, at a cadence the team can keep. Cutting a channel is a valid recommendation. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and voice.

## When to use

- "Distribute this", "promote our new report", "how do we get eyes on this guide", "where should we post this", "LinkedIn rollout for the launch", "should we syndicate this", "we publish every week and nobody reads it", "we post everywhere and engagement is flat".
- A flagship piece (report, guide, data study) about to launch, or a program whose reach is low.
- Not for turning the piece into other formats first: use `content-repurposing`, then come back.
- Not for paid campaigns beyond boosting content: use `linkedin-ads-plan` or `channel-mix-planner`.
- Not for pitching journalists in depth: use `journalist-pitch` with `media-list-builder`.

## What you need

Required:
- **The content**: URL or file, and whether it is one piece, a series or a launch moment.
- **Its goal and call to action**: subscribers, demo requests, signups, awareness in a segment.
- **The audience**, specifically: "operations leads at 50–500 person logistics firms", not "businesses".

Ask for, or assume and state:
- **Channels already run**, with audience size and recent engagement: newsletter subscribers and open rate, company and founder LinkedIn followers, communities the team belongs to, partners.
- **History**: which past pieces travelled and through which channel. Without it, scores are hypotheses.
- **Capacity**: hours this week and per week after launch.
- **Paid budget**, if any.
- **People who can post**: founder, experts, employees willing to share.

## Data and tools

- **In Slate:** Brand Kit gives the ICP, voice, CTAs and competitors. Pages and site analytics show sessions and key events by channel (Organic Social, Email, Referral) for past pieces, which channels have actually sent engaged readers. Web research reads the piece and finds the communities, newsletters and publications that cover its topic. Outreach (app only) runs an outreach campaign to the people you want to share with or pitch, LinkedIn through the connected outreach provider, launched only after your approval. Images and Short video (app only) make the visuals and clips each channel needs. Tasks assigns the checklist rows.
- **With the Slate MCP server:** `get_brand_context` for audience and voice. `web_research` with `action: "scrape"` reads the piece; `action: "google_search"` with queries such as `<topic> newsletter` or `site:reddit.com <topic>` finds where the topic is discussed. `query_pages` with `view: "list"` and `filters.channel_group` set to `["Organic Social"]`, `["Email"]` or `["Referral"]` shows which past pages each channel sent sessions and key events to. `create_artifact` stores the plan; `save_task` with `title`, `brief` and `dueAt` creates one task per checklist row. Outreach, images and video aren't available through MCP.
- **Without Slate:** GA4 traffic by channel for past pieces, native analytics from each social platform and the newsletter tool, and the agent's web search for communities and newsletters. The plan and copy work the same way.

## Procedure

1. **Read the piece and the brand.** Note the three to five strongest ideas, numbers or quotes in it: these become the hooks. Confirm the goal, call to action and audience in one message with every other question.
2. **Score channels on engagement, not presence.** For each candidate ask: does this audience consume this kind of content here (evidence: past referral sessions, engagement on similar posts, active threads), does the format fit, what standing do we have here (followers, relationships, membership), and what does it cost in hours? Rate high, moderate or low. Keep the 3–5 high channels. A B2B technical audience having TikTok accounts is presence; reading long analyses in two industry newsletters is engagement. Starting maps by audience type are in `references/channel-playbooks.md`.
3. **Balance owned, earned and paid.** Owned channels (site, newsletter, your social accounts, community) anchor the plan; earned (partners, communities, journalists, newsletters run by others, podcasts) extends it; paid only amplifies pieces that already earned organic engagement, for example posts in the top quarter of your recent posts by engagement rate. For most programs paid is 0–20% of distribution effort.
4. **Match format to channel.** Long analysis fits newsletters, the blog and long LinkedIn posts; a striking statistic fits a social graphic; a conversation fits a podcast. Where the audience is on a channel but the format doesn't fit, list the derivative needed and hand it to `content-repurposing`; never push the wrong format.
5. **Sequence the launch.** Example shape for a flagship piece: launch day on owned channels (newsletter, founder and company posts); days 2–3 in the communities and with partners who agreed to share; week 1–2 earned pitches to newsletter writers and journalists with a specific angle each; days 7–14 a second angle on social from a different hook; day 14 onwards boost the best organic performer if there is budget; weeks 3–6 derivatives (clips, carousel, guest post, podcast talking points). Adjust to the piece; a small post needs two or three of these steps, not all.
6. **Set the sustaining cadence** within each channel's norms and the team's capacity (norms in the reference). A campaign spike only lands when the baseline exists; if there is none, say so and plan the baseline first.
7. **Write the copy, native to each channel, in the brand voice.** LinkedIn: the hook in the first line, one idea, a specific takeaway, written as the person posting. Email: a subject line that earns the open rather than announces ("Issue 42" is dead), one call to action. Communities: lead with the useful part, follow each community's rules, disclose the affiliation, never just drop a link. Pitches: three to five sentences tied to the recipient's recent work. Never paste one blurb everywhere.
8. **Get approval before anything goes out.** Show the exact copy and recipients for every post, message and pitch; nothing is posted, sent or launched without an explicit yes.
9. **Build the checklist** with one row per asset and channel: asset, channel, format, copy (final text or link), owner, date, wave, status, and result columns (reach, engagement, clicks, key events) filled at 7 and 30 days.
10. **Set the review.** Per-channel metrics decide keep or cut each quarter; a channel that underperforms for two or three quarters is cut, not defended. Check the plan against the failure patterns in the reference before handing over.

## Output

A distribution plan (artifact or document) and the checklist (CSV, sheet or tasks).

```markdown
## Distribution plan: <piece>, <launch date>
Goal: <metric>. CTA: <action>. Audience: <specific segment>.

### Channels
| Channel | Owned / earned / paid | Evidence of engagement | Format | Score | Keep or cut |

### Sequence
| Day | Channel | Asset | Hook | Owner | Status |

### Copy, ready to approve
#### LinkedIn (founder), day 0
<text>
#### Newsletter, day 0
Subject: … Preview: … Body: …
#### Community: <name>, day 2
<text, with disclosure>

### Measurement
| Channel | Metric | 7-day result | 30-day result | Keep / cut at review |
Next review: <date>.
```

## Quality checks

- Every kept channel cites evidence of engagement or is labelled a hypothesis to test in the first review.
- Each channel's copy is written for that channel; no two channels share the same text.
- Cadence fits both channel norms and the stated capacity.
- Paid spend applies only to pieces with organic engagement evidence, and the plan names which.
- Every checklist row has an owner, a date and final copy or a link to it.
- Nothing in the plan posts, sends or launches without an explicit approval step.

## Common mistakes

- **Publish and hope.** Publishing is not distribution; plan it while the piece is being made.
- **Everywhere at once.** Spreading effort across eight channels gives each too little to work. Concentrate.
- **One blurb pasted on every platform.** Identical posts underperform on all of them.
- **Boosting what nobody liked.** Paid rarely rescues a piece that earned no organic engagement.
- **Community link drops.** Posting a link with no context in a community gets it removed and the account ignored.
- **One share and done.** A flagship piece deserves several angles over weeks, not one post on launch day.
- **No review.** Without per-channel results the same weak channels get the same effort next quarter.

## Related skills

- `content-repurposing`: make the derivatives a channel needs.
- `linkedin-post-writer`: longer work on founder and brand posts.
- `newsletter-writer`: the issue that carries the piece.
- `journalist-pitch` and `media-list-builder`: earned coverage.
- `community-engagement-plan`: how to show up in communities over time.
- `employee-advocacy-kit`: posts the team can share.
- `content-roi-report`: which channels and pieces drove signups afterwards.
