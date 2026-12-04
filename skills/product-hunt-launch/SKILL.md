---
name: product-hunt-launch
description: "Prepares, runs and follows up a Product Hunt launch: a fit check and honest goals, the day and hunter decision, the listing (name, tagline, description, thumbnail, gallery, video, maker comment), a supporter plan that stays inside Product Hunt's rules, an hour-by-hour launch-day run of show with a reply guide, and the follow-up that turns visitors into users. Use when someone says they are launching on Product Hunt, asks for a PH launch plan, tagline, first comment or gallery, wants to know the best day or time to launch, or needs to follow up after a Product Hunt launch."
license: MIT
compatibility: "Any AI agent. Web search helps to study past launches in the category; a browser shows Product Hunt pages that block automated fetches. Analytics access measures the result."
metadata:
  title: "Product Hunt launch"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, save_task, query_pages, create_artifact (Slate MCP); Brand Kit, Tasks, Images, Short video and Pages and site analytics in the Slate app. Product Hunt data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/product-hunt-launch"
  author: "Slate"
  version: "1.0.0"
---

# Product Hunt launch

A Product Hunt launch is one day of attention from early adopters, makers and investors, and most of its value is decided before that day: whether the product suits the audience, whether the listing explains it in five seconds, whether the people who already like you know when to show up, and whether the onboarding works for strangers. This skill plans the four weeks before, writes the listing, runs the day hour by hour and plans the follow-up, inside Product Hunt's rules on voting. It sets goals on signups and activation from your own analytics, not on a rank you can't control. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the listing starts from your positioning.

## When to use

- "We're launching on Product Hunt", "PH launch plan", "write our tagline / first comment / gallery", "best day to launch on Product Hunt", "how do we get supporters", "what do we do after the launch".
- Self-serve products people can try the same day: developer tools, AI tools, productivity and design software, consumer and prosumer apps.
- Not for the whole launch across every channel: use `launch-plan` (Product Hunt is one row in it).
- Not for other directories and launch sites: use `directory-submissions`.
- Not for building a waitlist months ahead: use `prelaunch-waitlist`.

## What you need

Required:
- **The product**: what it does, who it's for, the link, and how someone starts (free plan, trial, waitlist).
- **The window**: a target week, and whether anything fixes the date.
- **Who will be online on the day**: the makers who will answer comments, and their time zones.

Ask for, or assume and state:
- **Assets that exist**: logo, screenshots, demo video, customer quotes.
- **Audience you already have**: email list size, social followers, communities you're an active member of, customers. This decides how much of day-one traffic you can start yourself.
- **A launch offer**: a discount or extended trial for the Product Hunt community. Default: none.
- **Past Product Hunt launches** of this product, with dates and results.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience, differentiators and voice for the listing. Images (app only) makes gallery images in the brand's style; Short video (app only) makes the demo or teaser film. Tasks holds the four-week checklist with owners. Pages and site analytics show the visits, signups and key events Product Hunt sent, by page.
- **With the Slate MCP server:** `get_brand_context` for positioning and proof. `save_task` with `title`, `brief`, `dueAt` and `assignee` for each preparation item. `create_artifact` to keep the listing copy and run of show. After the launch, `query_pages` with `view: "list"`, `date_range` covering the launch week and `filters.source_medium` set to the Product Hunt values that appear in GA4 (look them up first; usually a `producthunt.com` referral) for visits and key events per landing page. Images and Short video aren't available through MCP; use the Slate app.
- **Without Slate:** the positioning from the team or a `product-marketing-context` file; GA4 for results. Product Hunt data itself (past launches, rankings, comments) isn't in Slate: read past launches in your category in a browser, or through Product Hunt's API, whose terms restrict commercial use, so check them first.

## Procedure

1. **Check fit before committing.** Product Hunt suits products a visitor can try within minutes without a sales call. Mark it a poor fit when the product is sales-led only, enterprise-only, a service, or not yet usable by strangers; say so and suggest `directory-submissions` or a later date. Then check readiness: signup works on mobile and desktop, onboarding reaches the first useful result without help, the landing page explains the product above the fold, and someone can answer support questions all day.
2. **Set goals from your own funnel.** Primary: signups from Product Hunt traffic within 7 days. Secondary: share of those signups that reach the activation event, and qualified conversations or partner leads. Rank is an outcome you report, not a goal you plan around. Write the measurement now: the UTM or `ref` value on the product link, the landing page, the key events.
3. **Pick the day and the hunter.** The Product Hunt day starts at 12:01 a.m. Pacific Time and lasts 24 hours, so launch at the start of a day. Tuesday to Thursday has the most visitors and the most competition; weekends have fewer of both, which suits a small audience. Avoid big platform events, major AI model releases and holidays in your main market. Self-hunting is normal; a well-known hunter mainly adds their followers' notifications, so use one only when they genuinely know the product. Schedule the post ahead from the submission form.
4. **Write the listing** with the specs and templates in `references/assets-and-runbook.md`: name, tagline (60 characters at most: what it is plus who it's for or the result), short description, thumbnail, 4–6 gallery images in a deliberate order, a demo video under 2 minutes, topics, makers, pricing type and the offer. Test the tagline on five people outside the company: they should be able to say what the product does.
5. **Write the maker comment** (the first comment, posted the minute you go live): who you are, the problem in one or two sentences, what the product does differently, what's free and the offer, and one specific question you want feedback on. 120–250 words, in the founder's voice, no feature list.
6. **Build the supporter list** four weeks out: customers, beta users, followers who engage, communities you contribute to, friends who are active on Product Hunt. Sort by time zone. Write the messages from the reference: announce you're live and ask for honest feedback or questions. Never ask for upvotes, never pay for or trade votes, never tie an offer to voting, and don't send people from one office network or brand-new accounts: Product Hunt discounts or removes votes that look coordinated and can unfeature the post.
7. **Prepare the follow-up before the day**: a welcome email for Product Hunt signups, the offer code working at checkout, a thank-you message for commenters, a short "what we learned" post outline.
8. **Run the day** with the hour-by-hour run of show in the reference: comment posted at go-live, supporter waves by time zone, social and email at their local mornings, every comment answered by a maker within 30 minutes during the day, signup and error monitoring every two hours, an end-of-day thank-you.
9. **Follow up within 7 days.** Reply to late comments, email the people who asked questions, add the badge to the site if you earned one, publish the lessons post, and send the numbers to `launch-retrospective`. Product Hunt's team decides which launches are featured on the homepage; if yours wasn't, say so in the report and judge the launch on owned results.

## Output

```markdown
## Product Hunt launch: <product>, <launch date> (12:01 a.m. PT)
Fit: <good / poor, why>. Hunter: <self / name, why>. Offer: <…>.

### Goals
| Goal | Measure | Target (vs own baseline) | Source |

### Listing
- Name: <…>
- Tagline (<n>/60): <…>  Alternatives: <…>, <…>
- Description: <…>
- Gallery: 1) <image: message> 2) … Video: <length, outline>
- Topics: <…>  Pricing: <free / free options / paid>  Makers: <names>

### Maker comment
<draft>

### Four-week plan
| Week | Task | Owner | Due | Done |

### Supporter plan
| Wave (PT) | Who | Channel | Message |

### Launch day run of show
| Time (PT) | Action | Owner |

### Follow-up
<emails, posts, badge, report date>
```

## Quality checks

- The tagline is 60 characters or fewer and says what the product does, not how good it is.
- No message, post or offer asks for upvotes, promises anything for a vote, or links straight to a voting action.
- The maker comment reads like a person, names one specific question, and contains no claim without a source.
- Gallery image 1 shows the product working, not a logo slide; every image is legible at thumbnail size.
- Goals are measured with your own analytics; the plan names the UTM or `ref` value and the landing page.
- Every launch-day hour has a named person online, including the overnight Pacific hours.

## Common mistakes

- **Treating rank as the goal.** A top-five finish with a broken onboarding produces a spike and no users. Plan for signups and activation.
- **Asking for upvotes.** It breaks Product Hunt's rules and the votes it brings are discounted anyway. Ask for feedback.
- **One big push at midnight.** A burst of votes followed by silence looks coordinated. Spread supporters across the day by time zone.
- **A feature list as the maker comment.** People respond to the story and the question, not the bullet list.
- **Launching something nobody can try today.** A waitlist launch collects followers, not users; be clear which one you want.
- **Going quiet after 6 p.m.** Late comments are visible on the page for weeks. Keep answering.

## Related skills

- `launch-plan`: the whole launch across channels; Product Hunt is one of them.
- `prelaunch-waitlist`: build the audience you'll need in the weeks before.
- `directory-submissions`: the other launch sites and directories.
- `on-brand-images`: the gallery images.
- `short-video`: the demo video.
- `onboarding-emails`: the welcome sequence for Product Hunt signups.
- `launch-retrospective`: measure the launch afterwards.
