---
name: podcast-launch-plan
description: "Plans a new company or founder podcast from the decision to launch through the first 90 days: a go or no-go check, the show's goal, audience and one-line promise, format and episode structure, cadence and seasons, a guest strategy with a first list and fit rules, the production workflow with an owner for every step, feed and directory setup, a launch-week plan, promotion per episode, and how success is measured (for B2B, guests and listeners who became pipeline, not downloads). Use when someone asks to start a podcast, plan a brand or founder podcast, choose a podcast format, build a guest list, plan a podcast launch, or decide whether a podcast is worth it."
license: MIT
compatibility: "Any AI agent. Web search helps to check competing shows; the brand's audience and positioning come from the user or a product-marketing context file."
metadata:
  title: "Podcast launch plan"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, create_artifact (Slate MCP); Brand Kit, Research (YouTube search), Web research, Semrush and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/podcast-launch-plan"
  author: "Slate"
  version: "1.0.0"
---

# Podcast launch plan

Plans a podcast a small team can keep running: why the show exists, who it's for, what each episode sounds like, who comes on, who does the work, how it reaches listeners in its first 90 days, and what counts as success. It starts with an honest go or no-go, because an abandoned feed stays public, and it ties every choice (format, guests, cadence, metrics) to one goal. Generic plans copy a media company's playbook and measure downloads; this one fits a marketing team's hours and, for B2B, measures the guests and listeners who turned into conversations with sales. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the audience and positioning are already there.

## When to use

- "We want to start a podcast", "plan our company podcast", "founder podcast", "what format should our show be", "build a guest list", "plan the podcast launch", "is a podcast worth it for us".
- Before the first recording, or to relaunch a show that stalled.
- Not for one episode's titles, notes and clips: use `podcast-show-notes`.
- Not for getting your people booked on other shows: use `podcast-guest-pitching`.
- Not for a webinar or event series: use `webinar-plan` or `event-playbook`.

## What you need

Required:
- **The goal**: pipeline from target accounts, category authority, a customer community, a founder's reach, or hiring. One primary goal.
- **The audience**: who should listen, in one sentence.
- **Capacity**: the host, who edits and publishes, and the hours and budget available each month.

Ask for, or assume and state:
- **Host**: who, and whether they have a point of view and protected time. Default: the founder or a senior practitioner.
- **Video or audio only**: default is video too when YouTube is a channel the brand uses.
- **Target accounts or guest wish list**, if the goal is pipeline.
- **Competing shows** the audience already listens to. Default: find them in step 3.
- **Launch date**: default about 10–12 weeks from the plan, so episodes can be banked first.

## Data and tools

- **In Slate:** Brand Kit gives audience, positioning, products and voice. Research (app only) searches YouTube for video podcasts in the niche, to see who already covers the topic and how. Web research finds competing shows and their recent guests. Semrush shows which topics people search for, to shape episode themes and the show name. Artifacts holds the plan.
- **With the Slate MCP server:** `get_brand_context` for audience and positioning; `web_research` with `action: "google_search"` and a `query` such as "<topic> podcast" to find competing shows, or `action: "scrape"` with a show's page `url` to read its recent episodes; `keyword_research` with `view: "related"` and `keyword_type: "questions"` for episode topics people search for; `create_artifact` for the plan. YouTube search isn't available through MCP yet.
- **Without Slate:** search Apple Podcasts, Spotify and YouTube for the topic by hand; ask five to ten customers which shows they listen to; take audience and positioning from the user.

## Procedure

1. **Go or no-go.** Launch only with: a host with protected time and a point of view; a named owner for editing, publishing and promotion; hours per episode estimated end to end (prep, recording, editing, notes, promotion) and covered; and a plan to have 4–6 episodes recorded before launch. If any is missing, recommend guesting on other shows for a quarter first (`podcast-guest-pitching`) and say why.
2. **Fix the goal and the listener.** Write one primary goal and one listener sentence ("heads of RevOps at 200–2,000-person SaaS companies who are rebuilding their forecasting"). The goal decides the guests, the format and the metrics; write down how each later choice serves it.
3. **Check the field.** Find 5–10 shows the listener already has: format, length, cadence, date of the last episode, recent guests, what they never cover. Many shows stop publishing early; a stale category is an opening. Note the gap your show fills.
4. **Write the concept.** The one-line promise ("<who> learn <what> from <whom>"), what makes it different from step 3's shows, and a name that says the topic (clear and searchable beats clever). Brief the cover art: readable at thumbnail size, few words, the show name large.
5. **Choose the format and structure.** Interview, solo, co-hosted, panel or narrative: compare them in `references/launch-checklist.md` against the goal and capacity. Write the episode template with timings (cold open, intro, the main segments, a recurring segment, the guest's CTA, outro). Pick a length the content can fill and keep it consistent.
6. **Set the cadence.** Weekly, every two weeks, or seasons of 8–12 episodes with a break. A small team usually does better with seasons: batch the recording, promote harder, pause without looking abandoned. Consistency matters more than frequency.
7. **Plan the guests.** Write fit rules from the goal (for pipeline: people at target accounts, customers, partners and practitioners with something new to say; for authority: the best practitioners regardless of company). Build a first list of 20–30 names in tiers, with why each fits and who can introduce them. Write the invitation, the prep pack (topics, not a script) and the release (where the recording may be used, quote approval, takedown). For B2B, check with sales before inviting anyone in an open deal, and never sell on the mic.
8. **Design the production workflow.** Every step with an owner and a day: book, prep call, record (each person recorded locally as a backup), edit, transcript, show notes, clips, publish, promote. Set the audio targets and the file naming. Use tools by function (recording, editing, hosting, transcription); the plan names the step, the team picks the tool.
9. **Set up distribution.** Host, RSS feed, directories, the website episode page, YouTube for video, a trailer. Use the setup checklist in the reference.
10. **Plan the launch.** Publish the trailer plus three episodes on launch day so new listeners can binge; a launch week of posts from the host, the brand and every launch guest; an email to the brand's list; a personal ask to early listeners to follow and rate the show.
11. **Plan promotion per episode.** Show notes and an episode page (`podcast-show-notes`), two or three clips, the guest share kit, a newsletter mention, and, for B2B, a note to sales on which episodes to send into which deals.
12. **Define success.** Metrics per goal from the reference table. Downloads are file requests, not people; judge a B2B show on guests who became conversations, episodes sales used, and listeners who mention the show (add "how did you hear about us" to forms and calls). Review at 90 days and at the end of each season: continue, change or stop.

## Output

```markdown
## Podcast plan: <show name>
Goal: <one>. Listener: <one sentence>. Go / no-go: <go, or what's missing>.

### Concept
Promise: <one line>. Name: <name> (+2 alternatives). Different from: <shows and the gap>.

### Format and episode template
<format, length, video/audio> | <segment, timing> table

### Cadence
<weekly / biweekly / seasons of n>; recording buffer: <n episodes before launch>

### Guests
Fit rules: <list>. First list: | Name | Company | Tier | Why they fit | Route in |

### Workflow
| Step | Owner | Day | Tool type |

### Distribution setup · Launch week · Per-episode promotion
### Measurement
| Goal | Metric | Source | Review date |

### 90-day timeline
| Week | Milestone |
```

## Quality checks

- One primary goal, and every later choice (format, guests, cadence, metrics) traces back to it.
- The go or no-go is explicit; missing capacity is named, not glossed over.
- Every workflow step has an owner and a day.
- Competing shows were checked, with dates of their last episodes.
- The guest list has fit reasons, and the release covers usage, quote approval and takedown.
- Metrics fit the goal; downloads are not the headline for a B2B pipeline show.
- No audience, download or conversion numbers were invented; any target is labelled a target.

## Common mistakes

- **Launching without a buffer.** The third week's episode is where most new shows slip. Bank episodes first.
- **Guests chosen for follower counts.** For B2B, the right 500 listeners beat a big audience that will never buy.
- **A name that needs explaining.** If the topic isn't in the name or the one-liner, nobody searching finds it.
- **The show as an ad.** Listeners leave when every episode turns into a pitch.
- **Measuring downloads alone.** They can't tell you whether the show reached buyers.
- **No owner for promotion.** Publishing is not distribution; episodes nobody promotes go unheard.

## Related skills

- `podcast-show-notes`: titles, notes, chapters, clips and the guest kit for each episode.
- `podcast-guest-pitching`: get your people booked on other shows first, or alongside.
- `video-to-content`: articles and clips from video episodes.
- `icp-and-personas`: when the listener isn't defined yet.
- `content-strategy`: where the podcast fits among the brand's other formats.
- `founder-brand-strategy`: when the show is mainly the founder's platform.
