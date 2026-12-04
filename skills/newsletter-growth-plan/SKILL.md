---
name: newsletter-growth-plan
description: "Builds a 90-day plan to grow a newsletter's engaged subscribers, not just its list: a baseline of net growth and signup sources, the leaks to fix first (signup page, form placement, confirmation, welcome), then the two or three growth channels that fit (lead magnets, a referral program, recommendation swaps with other newsletters, partner and paid recommendations, social, search), each with setup steps, a weekly target labelled as an estimate, and a quality check by source. Use when someone asks how to grow a newsletter, get more subscribers, set up a newsletter referral program, find newsletters to swap recommendations with, use lead magnets for list growth, or why the list isn't growing."
license: MIT
compatibility: "Any AI agent. Web search helps to find partner newsletters and read signup pages; the email platform's growth and source data and GA4 signup events make the baseline and targets real."
metadata:
  title: "Newsletter growth plan"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Web research, Pages and site analytics, Sheets and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/newsletter-growth-plan"
  author: "Slate"
  version: "1.0.0"
---

# Newsletter growth plan

Grows the number of people who read and click, which is the number that matters to sponsors, sales and deliverability, rather than a list padded with giveaway entrants who never open. It starts with a baseline (net growth after unsubscribes and removals, where signups come from, how each source engages), fixes the leaks that waste existing traffic, then picks two or three channels that fit the newsletter's size and audience and turns each into weekly steps and targets. Every channel is judged by how many of its new subscribers click in their first 30 days. Generic plans list twenty tactics from "go viral on X" to "buy ads" with no order, no numbers and no check on quality. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "How do we grow our newsletter", "get more subscribers", "set up a referral program for the newsletter", "find newsletters to swap recommendations with", "lead magnets for list growth", "the list isn't growing".
- Company newsletters (B2B or B2C) and creator or founder newsletters, on any platform.
- Not for writing issues: use `newsletter-writer`. Not for building the lead magnet itself: `lead-magnet-builder`.
- Not for a customer referral program that rewards purchases: `referral-program`.
- Not for nurturing new subscribers toward a purchase: `email-sequence`.

## What you need

Required:
- **The newsletter's promise**: who it's for, what they get, how often.
- **Current size and growth**: subscribers now, new subscribers and removals (unsubscribes, bounces, cleaned) per month for the last 3–6 months. Without them the plan starts by collecting them.

Ask for, or assume and state:
- **Signup sources**: which forms and pages bring subscribers (most platforms record the form or source per subscriber).
- **Engagement by source**: click rate in the first 30 days for subscribers from each source.
- **The goal**: engaged subscribers by a date, sponsor readiness, pipeline, or reach. Default: more engaged subscribers in 90 days.
- **Budget and time**: hours a week and any money for paid recommendations or rewards. Default: no paid spend, 3–5 hours a week.
- **Platform**: features differ (built-in referral programs, recommendation networks, paid boosts). Default: platform-neutral steps.
- **Assets**: existing content, templates or tools that could become lead magnets; partners the team already knows.

## Data and tools

- **In Slate:** Brand Kit gives audience, positioning and voice. Pages and site analytics shows which pages get the most traffic and which produce newsletter signups (a GA4 key event) by channel, so forms go where readers already are. Web research finds partner newsletters through Google results and reads their signup and sponsor pages for audience and published size. Sheets scores the partner list. Artifacts holds the plan.
- **With the Slate MCP server:** `get_brand_context` for audience and positioning; `query_pages` with `view: "list"`, `sort.field` set to `key_events.<signup event>` and `filters.key_events` to rank pages by signups, or sorted by sessions to find high-traffic pages without a form; `web_research` with `action: "google_search"` and a `query` such as `<topic> newsletter` or `site:substack.com <topic>` to find partners, and `action: "scrape"` to read their pages; `create_artifact` for the plan.
- **Without Slate:** the email platform's growth and source reports, GA4 for signup events, and web search for partners.

Slate has no data on other newsletters' subscriber counts; use what each newsletter publishes, and label unpublished sizes unknown.

## Procedure

1. **Build the baseline.** Per month for 3–6 months: new subscribers, removals, net growth, and growth as a share of the list. Per source: share of new subscribers and the share who click at least once in their first 30 days. Mark sources that bring subscribers who don't engage.
2. **Set the goal in engaged subscribers** (clicked in the last 90 days), with the raw list as a secondary number. Targets are ranges, labelled estimates, based on the baseline.
3. **Fix the leaks before adding channels.** In order:
   - **Signup page**: the promise in one line, who it's for, frequency, a sample issue or recent subjects, proof (readers' quotes or a published count, only if true), one field.
   - **Placement**: a form on the top 10 pages by traffic, at the end of every post, and on the homepage. Most growth for company newsletters comes from traffic the site already has.
   - **Confirmation**: if double opt-in, the share who confirm (fix the confirmation email if under about 70%).
   - **Welcome email**: delivered at once, repeats the promise, asks for a reply, links the best past issue. Use `email-sequence` for a longer welcome.
   - **Early unsubscribes**: if many leave within 30 days, the promise and the content don't match.
4. **Choose two or three channels** with `references/growth-channels.md`. Match them to size and assets:
   - Under about 1,000 subscribers: on-site capture, one lead magnet, personal networks and social posts by the author.
   - About 1,000–10,000: add recommendation swaps with similar-size newsletters and a referral program.
   - Larger: add paid recommendations and partner placements, judged by cost per engaged subscriber.
   One channel well run beats five started.
5. **Plan each channel as weekly steps**: setup tasks with owners, the weekly target, and the quality check (30-day click rate of its subscribers against the list average).
6. **Find swap partners** (if chosen): newsletters on a related topic for the same reader, not a direct competitor, within about half to double your size, sending regularly. Record name, link, published size or "unknown", audience overlap in a line, and contact route. Draft a short, specific swap proposal: what you'll offer (a recommendation in your issue or on your confirmation page), what you'd like, and the dates.
7. **Design the referral program** (if chosen): 2–3 reward tiers people want and you can deliver cheaply (a bonus resource, a template pack, a call or merchandise only at higher tiers), a referral counted only when the new subscriber confirms, a fraud check (bursts of signups from one address pattern or domain), and the referral block in every issue.
8. **Keep consent clean.** Every new subscriber signs up themselves: never import event attendees, customers, partner lists or "list swaps" of addresses. Swaps exchange recommendations, not addresses. Use double opt-in for giveaways, paid recommendations and co-registration. State reward terms for the referral program.
9. **Plan measurement.** Weekly: new subscribers by source, net growth, engaged subscribers. Monthly: 30-day click rate by source, cost per engaged subscriber for paid channels, swap yields per partner, referral share of growth. Drop any channel whose subscribers click at less than half the list average after two months.

## Output

```markdown
## Newsletter growth plan: <newsletter>, <date>
Promise: <one line> | Now: <subscribers, engaged subscribers, net growth/month> (<source, date>)
Goal: <engaged subscribers by date> (estimate: <range>, from <baseline>)

### Baseline by source
| Source | New/month | Share | 30-day click rate | Keep / fix / drop |

### Fix first (weeks 1–2)
| Leak | Evidence | Fix | Owner |

### Channels (weeks 2–12)
| Channel | Why it fits | Setup steps | Weekly target (estimate) | Quality check |

### Swap partners (if chosen)
| Newsletter | Link | Published size | Audience fit | Contact | Status |

### Referral program (if chosen): tiers, counting rule, fraud check, placement
### Measurement and review dates
```

## Quality checks

- The baseline uses net growth (after removals), not gross signups.
- Every target is a range labelled as an estimate, tied to the baseline.
- Leaks are fixed in the plan before new channels start.
- Each channel has a quality check based on clicks, not opens.
- Partner sizes are published figures or marked unknown; nothing is guessed.
- No tactic adds people who didn't sign up themselves; incentivised sources use double opt-in.
- The plan fits the stated hours and budget.

## Common mistakes

- **Counting signups, not readers.** A giveaway that adds 5,000 people who never click hurts deliverability and sponsors notice.
- **New channels on a leaky page.** Fix the signup page and placement first; they multiply every channel.
- **Swapping lists.** Exchanging addresses breaks consent rules; swap recommendations.
- **Rewards nobody wants or everyone games.** Count referrals only after confirmation and watch for bursts.
- **Tactics by the dozen.** Two or three channels, run weekly for 90 days, then judge.
- **Ignoring removals.** Growth that matches the unsubscribe rate is standing still.

## Related skills

- `newsletter-writer`: the issues that keep new subscribers reading.
- `lead-magnet-builder`: build the asset for the lead-magnet channel.
- `email-sequence`: the welcome and nurture new subscribers receive.
- `referral-program`: a customer referral program tied to purchases.
- `win-back-campaign`: re-permission and removal for subscribers who stopped reading.
- `email-deliverability-audit`: protect delivery as the list grows.
