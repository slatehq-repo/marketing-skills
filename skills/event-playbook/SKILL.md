---
name: event-playbook
description: "Plans a conference, trade show or industry event before, during and after: whether to go and in what role (attend, speak, host a side event, sponsor or exhibit), ROI targets worked backwards from the full cost, a tiered target account list, meetings booked before arrival, a booth and meeting plan with staffing, a qualifying question and lead capture with context, a side dinner, content capture, follow-up in tiers within 48 hours, and a 30/60/90-day ROI check that keeps new pipeline apart from deals that already existed. Use when someone asks for a conference plan, trade show plan, booth plan, event strategy, how to book meetings at an event, event follow-up, whether to sponsor or exhibit at an event, or whether an event was worth the money."
license: MIT
compatibility: "Any AI agent. Web search helps to read the event's site, speakers and sponsors; CRM access makes the target list and the ROI check exact. Attendee lists and lead-scan exports come from the organiser."
metadata:
  title: "Event playbook"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, save_task, create_artifact (Slate MCP); Brand Kit, Web research, Sheets, Tasks, HubSpot sync and Outreach in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/event-playbook"
  author: "Slate"
  version: "1.0.0"
---

# Event playbook

Plans one in-person event around a number the business cares about: qualified meetings and the pipeline they produce. It decides the role first (attending with pre-booked meetings often beats a booth), sets targets from the full cost, builds the list of people worth meeting, books those meetings before anyone travels, runs the floor with a qualifying question and notes on every conversation, and follows up within 48 hours while people still remember the conversation. Generic plans stop at the booth; this one ends with an honest ROI check at 30, 60 and 90 days. In [Slate](https://slatehq.com) it also reads your Brand Kit, and web research reads the event's speaker, sponsor and agenda pages for you.

## When to use

- "Plan our presence at <conference>", "trade show plan", "booth plan", "should we sponsor <event>", "how do we book meetings at <event>", "event follow-up emails", "was <event> worth it", "event budget".
- Conferences, trade shows, industry summits, user groups and regional events, in any role: attendee, speaker, side-event host, sponsor or exhibitor.
- Not for webinars and virtual events: use `webinar-plan`.
- Not for a newsletter, podcast or YouTube sponsorship: use `sponsorship-evaluator`.
- Not for the talk proposal itself: use `awards-and-speaking`.

## What you need

Required:
- **The event**: name, dates, city, website, and the packages on offer if sponsoring.
- **The goal**: meetings with new prospects, existing pipeline, customer expansion, recruiting partners, or brand presence. One primary goal.
- **Who goes**: names, roles and days on site.

Ask for, or assume and state:
- **Budget**, every line: sponsorship or booth, build and shipping, travel and hotels, staff days, side event, giveaways.
- **Funnel rates**: meeting-to-opportunity rate, average opportunity size, and what a qualified meeting costs from other channels. Without them, say the targets are placeholders.
- **Target accounts** already in play (ABM list, open deals, key customers in the region).
- **Past results** at this event: meetings, pipeline, cost.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience and differentiators for booth messaging and outreach. Web research reads the event's site, speaker list, sponsor and exhibitor list and agenda, and finds who has posted that they're attending. Sheets holds the target list and the lead log, with AI columns to tag fit and tier. HubSpot sync (app only) shows which target companies are customers or open deals and, afterwards, which deals were created after the event. Outreach (app only) runs a LinkedIn meeting-request campaign to the target list after you approve it. Tasks holds the timeline.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (`query`, for example `"<event name>" speaker` or `"see you at <event>"`) and `action: "scrape"` (`url`) for the event's pages; `import_csv_to_sheet` for the attendee or lead-scan export; `save_task` (`title`, `brief`, `dueAt`, `assignee`) for the timeline; `create_artifact` for the plan and the team brief. HubSpot sync and Outreach aren't available through MCP yet.
- **Without Slate:** the organiser's attendee app and lead-scan export, the CRM for accounts and deals, a spreadsheet for the list, and email and LinkedIn for outreach.

## Procedure

1. **Count the buyers, not the attendees.** Ask the organiser for the attendee breakdown by title, industry and company size; check last year's speakers and sponsors and the event's LinkedIn page. Estimate how many attendees match your ICP. A 5,000-person event with 150 buyers is a 150-person event for you.
2. **Choose the role.** Attend with pre-booked meetings (lowest cost), speak (credibility, a recording), host a side event (deep conversations with chosen accounts), or sponsor/exhibit (presence and walk-up traffic). Combine where it pays: a speaking slot plus a dinner often beats a large booth. Use the go/no-go rule in step 3.
3. **Set ROI targets from the full cost.** Total cost = every budget line plus staff days. Pipeline target = total cost × the pipeline-to-spend ratio you expect from paid channels. Meetings needed = pipeline target ÷ (meeting-to-opportunity rate × average opportunity size). Example with made-up numbers: $40,000 total cost × 5 = $200,000 pipeline; at 40% of meetings becoming $25,000 opportunities, you need 20 qualified meetings, so $2,000 per meeting. Go if that cost per meeting beats or matches your other channels, or if a strategic reason is written down; otherwise downgrade the role. Worksheet: `references/event-templates.md`.
4. **Build the target list** five to six weeks out: Tier 1 named accounts (open deals, ABM list), Tier 2 ICP companies attending, Tier 3 customers attending (expansion and references). Sources: the attendee app, speaker and sponsor lists, posts saying "I'll be at", the CRM filtered by region. 30–80 people for a small team, each with an owner.
5. **Book meetings before you travel.** From four weeks out: a personal email and a LinkedIn message per person, a specific reason that concerns them, a 20-minute ask with a place and two time options. Account owners invite their own customers and open deals. Aim to arrive with at least half the meeting target booked, and confirm every meeting two days before.
6. **Plan the presence.** Booth: one message about the buyer's problem, a demo station, a staffing rota in 2–3 hour shifts with named roles, one qualifying question, and a lead form with four fields (fit, problem in their words, temperature, agreed next step). Meetings: a booked room or a fixed spot and a shared calendar. Side event: 8–14 seats, invitations three weeks out, target accounts plus one or two respected practitioners and a happy customer, no pitch. Speaking: recording rights agreed, one closing slide with a single resource, not a demo form.
7. **Brief the team** a week out with the template in the reference: goals and targets, the target list with one line per person, the qualifying question, what to capture, the schedule, lead routing and follow-up owners.
8. **Run the event.** Log context within the hour after every real conversation; a badge scan alone is a name without a story. Hold a 15-minute stand-up each morning: meetings held against target, hot leads, changes. Upload leads every night. Capture content: the talk recording, photos, short customer clips with permission, notes for a recap post.
9. **Follow up in tiers.** Hot (next step agreed): a personal email within 24 hours that refers to the conversation, with a calendar link. Warm (good conversation, no step): within 48 hours, one asset tied to what they said. Scan only: one light note within a week, or nothing. Customers go to their account owner. Never load badge scans into a sales sequence.
10. **Check ROI at 30, 60 and 90 days.** Count qualified conversations, meetings held, opportunities created after the event's first day and their pipeline, and closed-won. Deals that existed before the event are "influenced" and reported on a separate line. Add a "Where did you hear about us?" answer for event mentions. Compute cost per qualified meeting, cost per opportunity and pipeline to cost. Hold a debrief at T+14: keep, change or drop for next year.

## Output

```markdown
## Event plan: <event>, <dates>, <city>
Role: <attend / speak / side event / sponsor>. Goal: <…>. Total cost: <…>.

### Targets
| Metric | Target | How calculated |
(qualified meetings, pre-booked meetings, opportunities, pipeline, cost per meeting)

### Target list
| Person | Company | Tier | Why them | Owner | Outreach status | Meeting time |

### Presence plan
Booth / meetings / side event / talk: <details, rota, qualifying question>

### Timeline T-90 to T+90
| Date | Task | Owner | Done |

### Follow-up rules
| Tier | Rule | Message | Sender | Deadline |

### ROI check
| Checkpoint | Meetings | Opps (new) | Pipeline (new) | Influenced (existing) | Closed-won | Cost per meeting |
```

## Quality checks

- The go/no-go decision rests on ICP attendees and cost per qualified meeting, not total attendance.
- Total cost includes travel, hotels, shipping and staff days, not only the sponsorship fee.
- Every target account has an owner, and at least half the meeting target is booked before travel or the plan says why not.
- The lead form captures context and a next step, not only contact details.
- Follow-up deadlines are 24 hours for hot leads and 48 hours for warm ones, with a named sender.
- The ROI check separates new pipeline from deals that existed before the event.
- Every assumed rate is labelled as an assumption.

## Common mistakes

- **Buying the booth first.** The package is easy to buy and hard to justify. Decide the role from the meetings maths.
- **Hoping for walk-ups.** Booked meetings produce most event pipeline; walk-up traffic is a bonus.
- **Badge scans as leads.** A scan is a person who walked past. Count qualified conversations.
- **Follow-up two weeks later from a generic sequence.** The event was fine; the delay lost it.
- **Claiming every deal at an attending account.** A renewal opened before the event isn't event pipeline; report it as influenced or lose finance's trust.
- **Judging all events by one bad one.** Each event has its own audience; judge it against its own targets over two or three years.

## Related skills

- `abm-target-list`: tier the accounts before building the event list.
- `cold-email-sequence`: the pre-event meeting requests.
- `awards-and-speaking`: get the talk accepted.
- `post-call-follow-up`: follow-up emails after each meeting.
- `marketing-pipeline-report`: sourced and influenced pipeline across all channels.
- `sponsorship-evaluator`: newsletter, podcast and YouTube sponsorships.
