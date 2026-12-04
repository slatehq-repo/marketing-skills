---
name: webinar-plan
description: "Plans one webinar from topic to follow-up: a goal in meetings or trials worked backwards into a registration target, a topic and title the buyer would attend even if they never bought, speakers with written promotion commitments, a T-21 to T+7 timeline with owners, registration-page copy, promotion by channel with tracked links, a five-step reminder cadence, a minute-by-minute run of show and follow-up split by attendance segment. Use when someone says they're running a webinar, asks for a webinar plan, a promotion plan, a registration page, reminder emails or webinar follow-up, says too few registrants show up, or wants a webinar to produce pipeline instead of registrations."
license: MIT
compatibility: "Any AI agent. Registration, attendance, watch time, polls and questions come from the webinar platform's export; analytics and CRM access make the measurement exact."
metadata:
  title: "Webinar plan"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, save_task, create_artifact, query_pages (Slate MCP); Brand Kit, Calls, Pages and site analytics, HubSpot sync, Images and Tasks in the Slate app. Webinar platform data is not in Slate."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/webinar-plan"
  author: "Slate"
  version: "1.0.0"
---

# Webinar plan

Plans one webinar end to end: a topic the buyer would attend even if they never bought, a registration target worked backwards from the meetings the business needs, a dated timeline from three weeks out to a week after, the registration page, reminders that get people to show up, a run of show that earns the next step, and follow-up that treats an engaged attendee, an early leaver and a no-show differently. Generic plans stop at promotion; most of a webinar's pipeline is made in the show-up sequence and the first 24 hours after it. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the page and emails start from your positioning and voice.

## When to use

- "We're running a webinar on …", "plan our webinar", "webinar promotion plan", "write the registration page", "webinar reminder emails", "our show-up rate is low", "what do we send after the webinar", "how do we get pipeline from webinars".
- Live webinars, live-then-on-demand sessions, panels, customer training and joint webinars once the partner terms are agreed.
- Not for turning the recording into articles, clips and posts: use `webinar-to-content`.
- Not for conferences, trade shows and in-person events: use `event-playbook`.
- Not for the partner agreement behind a joint webinar (lead ownership, consent, approvals): use `co-marketing-plan` first.

## What you need

Required:
- **Audience and goal**: who it's for (role, company type, customer or prospect) and one primary business result: meetings, trials, product adoption or retention.
- **Date window and platform** (Zoom Webinars, ON24, Livestorm, Riverside, StreamYard, LinkedIn Live or similar).
- **The next step** offered to attendees: demo, trial, assessment, template, upgrade.

Ask for, or assume and state:
- **Topic and speakers.** If missing, propose three topics from sales and support questions (step 2).
- **Reach**: email list size and how much of it opens, the speakers' followings, partners willing to promote, paid budget. Default: organic only.
- **Past webinars**: registrations, show-up rate, meetings booked. Without them, use the directional ranges in `references/timeline-and-copy.md` and say so.
- **Funnel rates**: meeting-to-opportunity rate and average deal size, to put a pipeline number on the goal.

## Data and tools

- **In Slate:** Brand Kit gives audience, positioning, voice and CTAs for the page and emails. Calls (app only) shows the questions prospects actually ask on recorded calls, the best raw material for a topic. Pages and site analytics shows registration-page visits and the registration key event by channel. HubSpot sync (app only) tells you which registrants are customers or already in an open deal, so follow-up goes to the right owner. Images (app only) makes the promo graphics; Tasks holds the timeline with owners.
- **With the Slate MCP server:** `get_brand_context`; `save_task` (`title`, `brief`, `dueAt`, `assignee`) for each timeline line; `create_artifact` (`title`, `content_text`) for the plan; after the event, `query_pages` with `view: "list"`, a `date_range` covering the promotion window and `filters.key_events` set to your registration event to see which pages and channels produced registrations. Calls, HubSpot sync and Images aren't available through MCP yet.
- **Without Slate:** positioning from the team or a `product-marketing-context` file; GA4 for page conversion; the CRM for routing. In every case, registrations, attendance, watch time, polls, questions and chat come from the webinar platform's export: Slate doesn't read webinar platforms.

## Procedure

1. **Fix the goal and work backwards.** Write the target as meetings (or trials) and convert it with your own rates: meetings ÷ attendee-to-meeting rate = attendees; attendees ÷ show-up rate = registrations; registrations ÷ page conversion = page visits. Example with made-up rates: 15 meetings at 8% of attendees needs about 190 attendees; at 40% show-up, about 470 registrations; at 30% page conversion, about 1,570 visits. If your reach can't supply the visits, change the goal, the format or the budget now and say which.
2. **Pick a topic the buyer would attend even if they never bought.** Sources, in order: questions from sales and support, questions in the communities your buyers use, searches with real demand. Keep a topic only if it names a problem the buyer has this quarter, promises a specific outcome, and your product is an honest next step. "Introduction to <product>" draws customers and students, not prospects.
3. **Write the promise and title.** Title = outcome + audience, plus a number or timeframe when true: "How a two-person marketing team reports AI search visibility in one page". Write three versions and keep the one a buyer would forward to a colleague.
4. **Choose speakers.** One host who runs the clock and one or two people who have done the thing. A customer or known practitioner brings more registrations and trust than a second colleague. Get each speaker's promotion commitment in writing: at least one post and one email or newsletter mention, each with their own tracked link.
5. **Plan the timeline** from T-21 to T+7 with an owner and a date per line, from the template in the reference. Registration opens by T-21; most registrations arrive in the final week, so that week carries the heaviest promotion.
6. **Write the registration page** with the reference template: outcome headline, who it's for, 3–5 "you'll leave with" bullets, speakers with one credibility line each, date and time shown in the visitor's time zone, a recording promise for people who can't attend, and the shortest form sales will accept (name, work email, at most one qualifying question). On a co-hosted page, add the consent line agreed with the partner.
7. **Plan promotion by channel**, each with its own tracked link (`utm-governance`): your list (announcement, value reminder, last call), posts from the speakers' personal accounts, partners and communities, a LinkedIn event where your audience lives there, and paid retargeting of recent site visitors. Cold paid traffic to a webinar mostly buys no-shows; add it only after the topic fills from owned channels.
8. **Set the reminder cadence**: confirmation with a calendar file at once, a value reminder at T-7 for early registrants, T-1 day, T-1 hour, and "we're live" with the join link at the start. Each message gives a reason to attend live: the live-only Q&A, a resource for attendees, a question you'll answer on air.
9. **Build the run of show**: open and restate the promise (0–3 min), three teachable points with proof (3–38), the transition and the one next step (38–43), Q&A (43–58), close with the next step again. Script the transition word for word. Name a producer for tech and chat and a moderator who logs every question with the asker's name. Dry run at T-2 on the real platform.
10. **Write the follow-up before the day**, split by segment with the reference table: engaged attendees get a personal email from the account owner within 24 hours that answers their question; attendees who didn't act get the recap and replay; early leavers get the replay with the timestamp they missed; no-shows get the replay and three takeaways within 24 hours and once more at T+3. Customers and open deals go to their owner, never into nurture.
11. **Measure at T+7 and T+30**: page conversion, registrations by source, show-up rate, average watch time, share who asked a question or answered a poll, CTA clicks, meetings booked within 14 days, pipeline at 30 days. Report each as its own number.

## Output

```markdown
## Webinar plan: <title>, <date>, <time in main time zones>
Goal: <number> <meetings/trials>. Next step offered: <…>. Platform: <…>.

### Funnel target (worked backwards)
| Stage | Rate used | Source (own data / directional) | Number needed |

### Topic, title and speakers
Promise: <…>. Title + two alternatives. Speakers: name, credibility line, promotion commitment.

### Timeline T-21 to T+7
| Day | Task | Owner | Done |

### Registration page
<copy, ready to paste>

### Promotion
| Channel | Message | Send date | Tracked link | Visits expected |

### Reminders
| When | Channel | Subject | Reason to attend live |

### Run of show
| Minute | Segment | Who | Notes |

### Follow-up by segment
| Segment | How identified | Message | Sender | When | Next step |

### Measurement
| Metric | Source | Checked on |
```

## Quality checks

- The goal is meetings, trials or adoption, not registrations, and the registration target follows from stated rates with their source.
- Every rate that isn't the user's own is labelled directional.
- The title promises an outcome for a named audience; the page has no feature list.
- The form asks only for what sales will use; a co-hosted page names both companies in its consent text.
- Every reminder has a send time, a channel and a reason to attend live.
- Follow-up exists for at least four segments, is written before the event, and has a sender and a 24-hour deadline for engaged attendees.
- Every timeline line has an owner and a date.

## Common mistakes

- **Counting registrations as success.** 600 registrations and two meetings is a poor webinar. Plan and report on meetings and pipeline.
- **A product tour as the topic.** Prospects come for their problem; the product enters as the way to do what you taught.
- **One reminder.** Show-up drops without the T-1 hour and "we're live" messages; send all five.
- **No reason to attend live.** If the recording is identical, people wait for it and then don't watch it.
- **The same "thanks for attending" email to everyone.** Engaged attendees need a person within a day, no-shows need the replay, customers need their account owner.
- **Six weeks of promotion.** People who registered weeks early forget; three weeks with a heavy final week works better.

## Related skills

- `webinar-to-content`: turn the recording into articles, clips, posts and emails.
- `co-marketing-plan`: agree lead ownership, consent and approvals with a co-host before promoting.
- `landing-page-copy`: a deeper pass on the registration page.
- `email-sequence`: the longer nurture after the webinar follow-up ends.
- `utm-governance`: link naming for each channel and speaker.
- `event-playbook`: conferences and in-person events.
