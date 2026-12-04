---
name: prelaunch-waitlist
description: "Plans and runs a waitlist before launch: the promise and the reason to join now, a signup page with two or three questions that decide who gets in first, consent and source tracking, where to find the first signups, an update cadence that keeps the list warm for months, optional move-up-the-list referrals with anti-abuse rules, invites in batches sized to onboarding capacity, and the launch-day sequence that turns the list into active users. Use when someone asks to build a waitlist, a coming-soon page, collect early signups, pre-launch marketing, a beta or early-access list, or how to keep a waitlist engaged until launch."
license: MIT
compatibility: "Any AI agent. The signup form and the list live in the team's email or form tool; a landing page builder hosts the page. Web search helps to find the communities and newsletters where the audience gathers."
metadata:
  title: "Prelaunch waitlist"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, save_task (Slate MCP); Brand Kit, Web research, Slate CMS, Artifacts and Tasks in the Slate app"
  homepage: "https://slatehq.com/skills/prelaunch-waitlist"
  author: "Slate"
  version: "1.0.0"
---

# Prelaunch waitlist

Builds the list of people who are waiting for the product before it exists, and keeps them waiting willingly. It writes the promise and the page, chooses the few questions that decide who gets in first, plans where the first hundreds of signups come from, sets an update rhythm so the list doesn't forget why it joined, and turns the list into users with batched invites and a launch-day sequence. Most waitlists fail in the quiet months between signup and launch; this plan treats that stretch as the main job. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning and voice.

## When to use

- "Build a waitlist", "coming-soon page", "collect early signups", "pre-launch marketing plan", "beta list", "early access program", "how do we keep the waitlist warm", "how do we invite people off the waitlist".
- Weeks to months before a launch, a private beta, a new product line or a new market.
- Not for Product Hunt launch day: use `product-hunt-launch`. Not for the whole launch across channels: use `launch-plan`.
- Not for building and publishing the page itself on Slate CMS: use `landing-page-builder`.
- Not for a referral program on a live product: use `referral-program`. Not for onboarding once people are in: use `onboarding-activation-cro`.

## What you need

Required:
- **What's launching** and the honest timing: a date, a month, or "not set yet".
- **Who it's for**: the target user and buyer, and the problem it solves.
- **What can be shown**: screenshots, a demo clip, a prototype, or only a description.

Ask for, or assume and state:
- **Launch style**: one open launch day, invites in batches, or a closed beta first. Default: batches, then an open launch.
- **What joiners get**: early access, a founding price, input on the roadmap, onboarding help. Only promise what the team will honour.
- **Owned channels**: founder audience, newsletter, existing customers, community.
- **Tools**: email or form tool, page builder, analytics. Markets the list will include (consent rules differ).
- **Onboarding capacity**: how many new users the team can support per week.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience and voice for the page and emails. Web research finds the communities, newsletters and upcoming-product sites where the audience gathers, and reads competitors' launch pages. The page can be built on Slate CMS (see `landing-page-builder`). Artifacts keeps the plan; Tasks holds the launch to-dos.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` for "<problem> community", "<category> newsletter" and similar, and `action: "scrape"` to read a page; `create_artifact` for the plan; `save_task` for each dated step. The form and list stay in your email tool.
- **Without Slate:** the agent's web search, an email tool that supports tags and double opt-in, and any landing page builder.

## Procedure

1. **Write the promise.** One sentence on the outcome, one on who it's for, one on what joining gets you, and the timing in plain words ("first invites in <month>" or "we'll write once a month until we open"). If the date may slip, say how you'll tell people.
2. **Decide what the list is for.** A launch-day audience wants size; a beta cohort wants fit; most products want both. This decides how many questions to ask and who goes first.
3. **Build the page.** Headline with the outcome, a real visual of the product, who it's for, what happens after joining, why to trust the team, a privacy line, and the form: email plus one to three questions (role, company size, main use case, current tool). Keep a question only if its answer changes the invite order or what you build. Thank-you page: what happens next, one open question ("what would make this a must-have for you?") and, if used, the referral link.
4. **Handle consent and tracking.** Say exactly what emails people will get. Use double opt-in where your markets or email tool require it. Record each signup's source (UTM or referrer) and keep unconfirmed signups out of the count.
5. **Decide on referrals.** "Move up the list" works when access is scarce and wanted. Count only confirmed referrals, cap credit per person, screen disposable emails, and show positions truthfully. Never invent a queue length or fake scarcity.
6. **Fill the list.** In order: the founder's own network and posts about building the product; existing customers and newsletter; communities where people already ask about the problem (take part first, link only where allowed); partners and adjacent products' newsletters; upcoming-product sites; and content on the problem when launch is months away. Try paid ads only after the page's organic signup rate is known. Track signups and confirmation rate by source every week.
7. **Keep it warm.** Confirmation email at once (what to expect, one question to reply to). A story email within a week (why this exists). Then an update every two to four weeks with real progress: screenshots, decisions shaped by the list, a date when it firms up. Invite 5–10 signups to short calls; their words shape the launch copy. Watch opens, replies and unsubscribes per email; a rising unsubscribe rate means the updates lack substance.
8. **Segment and order.** Score each signup on fit (answers) and engagement (opens, replies, referrals, calls). Best fit and most engaged go first.
9. **Invite in batches.** Size each batch to what onboarding and support can handle. Each invite has a claim deadline and one reminder; unclaimed spots roll to the next batch. Measure claim rate and activation per batch and fix what breaks before inviting more.
10. **Run launch day.** Email the remaining list with what's live, any promised founding offer with its real deadline, and one ask (try it, reply with feedback, or support the launch where it's public). Line it up with `product-hunt-launch` or `launch-plan`. Afterwards: one follow-up to non-starters, then tag the list by outcome.

## Output

```markdown
## Waitlist plan: <product>, <date>
Promise: <one line>. Timing: <…>. List purpose: <launch audience / beta cohort / both>.

### Page
Headline / visual / who it's for / what happens next / trust / privacy line
Form fields: email + <q1> + <q2> (each with how the answer is used)
Thank-you page: <next step, open question, referral link if any>

### Channels
| Channel | Action | Owner | Start | Weekly signup goal (set by team) |

### Email calendar
| Week | Email | Purpose | Ask |

### Referral rules (if used)
### Invite batches
| Batch | Who (segment) | Size | Invite date | Claim deadline | Success check |

### Launch-day sequence
### Metrics
| Metric | Source | Review cadence |
```

## Quality checks

- The page shows the real product or says plainly it's a preview.
- Every form question has a stated use.
- Consent wording matches what will actually be sent.
- Counts use confirmed signups only, by source.
- Every promise on the page (date, price, access) appears in the plan with an owner who will honour it.
- No fake scarcity, queue numbers or testimonials.
- Batch sizes are tied to onboarding capacity.

## Common mistakes

- **Silence.** Collecting emails, then writing nothing until launch; the list forgets you.
- **A page with no product.** Vague promises get vague signups.
- **Ten questions.** Each extra field costs signups; ask only what changes the order or the product.
- **A slipping date nobody announces.** Tell the list before they notice.
- **Inviting everyone at once.** Onboarding breaks and first impressions are lost.
- **Counting unconfirmed or bought addresses.** They inflate the list and hurt deliverability.

## Related skills

- `product-hunt-launch`: launch day on Product Hunt with the list behind you.
- `launch-plan`: the full launch across channels and teams.
- `landing-page-builder`: build and publish the waitlist page on Slate CMS.
- `referral-program`: referrals once the product is live.
- `onboarding-emails`: the emails after people get in.
- `community-engagement-plan`: show up in communities without spamming.
