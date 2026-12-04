---
name: review-generation-program
description: "Designs an always-on review program that asks customers for a G2, Capterra, TrustRadius, Google, Trustpilot or app-store review at the moment they've just seen value: chooses the platforms buyers and AI engines actually look at, sets event-based triggers from CRM and product milestones that apply to every eligible customer (no review gating), writes the ask emails and in-app prompts, sets incentive and disclosure rules that follow FTC rules and each platform's policy, assigns owners, and tracks review velocity, recency and rating mix. Use when someone asks how to get more reviews, a review generation campaign, a G2 review drive, how to ask customers for Google reviews, review request emails, a review strategy or how to improve our rating."
license: MIT
compatibility: "Any AI agent. A CRM or customer list with milestone dates (go-live, renewal, orders) is needed to set the triggers; web search helps to see which review sites rank and get cited for your category. Sending the asks happens in your email, CRM or product tools."
metadata:
  title: "Review generation program"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_citations, import_csv_to_sheet, save_task (Slate MCP); HubSpot sync, Sheets, Tasks, Web research, Live AI search, AI Tracker and Brand Kit in the Slate app. G2, Capterra and Trustpilot data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/review-generation-program"
  author: "Slate"
  version: "1.0.0"
---

# Review generation program

Builds a steady flow of honest reviews instead of a once-a-year drive. It picks the one or two review sites that matter for your buyers (and that AI engines cite when people ask for the best tools in your category), then asks every customer who reaches a defined moment of value, whether you expect them to be happy or not. That last rule is the difference between a program that lasts and one that breaks FTC rules and platform policies: no gating, no incentives tied to a positive review, every incentive disclosed, no scripted reviews. The output is a program a customer success or marketing team can run every week. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "How do we get more G2 reviews?", "review generation campaign", "ask customers for Google reviews", "review request email", "we only have 12 reviews", "our reviews are two years old", "Trustpilot invitations", "app store rating prompt".
- When a review profile is thin, stale or below competitors, before an analyst grid or category report, or before a launch.
- Not for replying to reviews: use `review-reply-writer`.
- Not for quoting reviews in marketing: use `testimonial-finder`.
- Not for mining reviews for customer language: use `review-voc-mining`.
- Not for a wider advocacy program (references, case studies, communities): use `customer-advocacy-program`.

## What you need

Required:
- **Business type**: B2B software, local business, ecommerce, app, or marketplace seller.
- **Customer moments you can detect**: go-live or onboarding complete, a usage milestone, renewal, order delivered, service completed, support ticket closed, with where each date lives (CRM, product analytics, order system).
- **Current profiles**: platforms, review counts, average rating, date of the newest review, competitors' counts.

Ask for, or assume and state:
- **Who sends**: account owners, customer success, the founder, or automated product messages. Default: personal emails from the account owner for B2B, automated for B2C.
- **Incentive budget**: none (default), or a platform-run incentive where the platform allows it.
- **Markets**: rules differ by country; default the main market.
- **Volume**: number of eligible customers a month, so the target is realistic.

## Data and tools

- **In Slate:** HubSpot sync (app only) gives contacts, companies, deals and lifecycle dates, so the agent can list who reached each trigger this week. Sheets hold the ask list with status per person. Tasks give each account owner their weekly list with a due date. Web research shows which review sites rank for "<brand> reviews" and "best <category>"; Live AI search and AI Tracker citations show which review sites AI engines cite for your category's prompts. Brand Kit gives voice and author persona for the ask emails. Review site data (G2, Capterra, Trustpilot) isn't in Slate yet: take counts and ratings from your vendor or business accounts.
- **With the Slate MCP server:** `web_research` with `action: "google_search"` and `query` "<brand> reviews" or "best <category> software", and `action: "llm_search"` with a `query` such as "best <category> tools for <audience>" to see which review sites AI answers cite; `query_citations` with `view: "domains"` and `search` set to a review site's name to see how often AI engines cite it for your tracked prompts; `import_csv_to_sheet` to load a CRM export as the ask list; `save_task` with `title`, `brief`, `assignee` and `dueAt` to give each owner their list; `get_brand_context` for voice. HubSpot sync is in the app only.
- **Without Slate:** a CRM or customer-list export with milestone dates; review counts from each platform's vendor or business dashboard; your email or CRM tool to send.

## Procedure

1. **Read the rules first.** Write the rules for this program from `references/asks-and-rules.md` and each chosen platform's current review policy page, with the date read. The non-negotiables: ask everyone who hits a trigger, not only likely promoters; never make an incentive depend on a positive review or a star rating; disclose any incentive; no reviews from employees, their families, agencies or partners posing as customers; never write or suggest review text; never threaten, punish or pressure anyone over a negative review; no contract terms that stop customers posting honest reviews.
2. **Choose platforms.** Score each candidate: buyers check it (0 to 3, from sales calls and what ranks for "<brand> reviews"), AI engines cite it for category prompts (0 to 2), competitors are present there (0 to 2), your current gap (0 to 3: few or old reviews scores high). B2B software usually picks one of G2, Capterra or TrustRadius as primary (Gartner Peer Insights for enterprise IT buyers); local businesses pick Google; ecommerce picks Google and Trustpilot or the marketplace; apps pick their stores. One primary and at most one secondary.
3. **Set the triggers.** Moments right after value, defined so they fire for every customer who reaches them. B2B: 30 to 45 days after go-live; a usage milestone that shows success (first report shared, first campaign launched); after a business review; 60 days before renewal. B2C: a set number of days after delivery or service; after a completed core action in an app. The only exclusions allowed: employees and partners, people who haven't used the product, people who opted out of email, and anyone asked in the last 90 days. Sentiment, NPS score or open tickets never exclude anyone.
4. **Set the cadence.** One ask and at most one reminder 5 to 7 days later; stop when they've reviewed. In apps, use the platform's own rating prompt (Apple and Google limit how often it can show) after a success moment, never after an error.
5. **Write the asks.** Use the templates in the reference file. Personal and short: why their view helps other buyers, the direct link to the review form for your listing, an honest time estimate, neutral prompts ("what you use it for, what works, what doesn't"), and the incentive disclosure if any. Offer support help in the same message for anyone with a problem, alongside the review link, never instead of it.
6. **Assign owners and reply rules.** Name who sends each trigger's asks, who checks new reviews daily, and who replies (see `review-reply-writer`), with replies to negative reviews within 2 business days.
7. **Set targets from the baseline.** Measure eligible customers per month and the current review count and recency. Target a steady monthly number rather than a burst, and track: asks sent, reviews received, review rate (reviews ÷ asks), share of reviews from the last 90 days, rating mix, reply time. Don't promise a review rate before the first month's data.
8. **Review monthly.** Which triggers produce reviews, which platforms move, what reviewers keep praising or criticising (route complaints to product and support), and whether rating mix has shifted.

## Output

```markdown
## Review program: <company>, v<n>, <date>
Rules read: <platform policy pages, FTC rule, date>. Incentive: <none / platform-run, disclosed>.

### Platforms
| Platform | Buyers check (0–3) | AI-cited (0–2) | Competitors (0–2) | Gap (0–3) | Role (primary / secondary / skip) | Reviews now | Newest review | Rating |

### Triggers
| Trigger | Source of the date | Who gets it (everyone who …) | Exclusions | Sender | Channel | Reminder | Expected monthly volume |

### Messages
<one ask and one reminder per trigger, with the review link placeholder and any disclosure>

### Owners and SLAs
<sender per trigger, review watcher, reply owner, 2-business-day reply rule>

### Scorecard (monthly)
| Month | Asks | Reviews | Review rate | Share last 90 days | Rating mix (5/4/3/2/1) | Median reply time |
```

## Quality checks

- Every trigger is an event that applies to all eligible customers; no step filters by sentiment, score or ticket status.
- No incentive depends on rating or sentiment, and every incentive is disclosed in the ask.
- Each platform's policy was read on its own page and dated; anything it bans is out.
- No message contains suggested review text.
- Each ask links straight to your listing's review form.
- Targets come from a measured baseline, not an assumed review rate.
- An owner and a reply deadline exist for negative reviews.

## Common mistakes

- **Gating.** Sending an NPS survey and asking only the 9s and 10s for a review is the classic version. It breaks Google's policy and can be deceptive under FTC rules. Ask everyone who hits the trigger.
- **Annual drives.** A burst of 50 reviews in one month followed by silence looks odd and goes stale. A steady flow keeps recency.
- **Paying for positivity.** "Leave us 5 stars and get a gift card" is illegal in the US and banned by platforms. Only unconditional, disclosed, platform-permitted incentives.
- **Writing reviews for customers.** Drafts, templates and "just copy this" produce identical reviews that platforms remove.
- **Too many platforms.** Ten thin profiles help nobody. One strong primary first.
- **Asking at the wrong time.** Right after signup or during an outage, the review describes the friction. Ask after value.

## Related skills

- `review-reply-writer`: reply to every review the program brings in.
- `testimonial-finder`: turn the best reviews into approved quotes for pages and decks.
- `review-voc-mining`: mine the reviews for customer language and complaints.
- `customer-advocacy-program`: references, case studies and champions beyond reviews.
- `analyst-relations`: grids built from reviews, and how analysts use them.
- `app-store-optimization`: ratings prompts and store listings for apps.
