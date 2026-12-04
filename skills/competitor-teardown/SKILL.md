---
name: competitor-teardown
description: "Reads one competitor end to end from its public pages: who it targets and what it promises, how it proves it, what it charges and how plans are packaged, how a visitor becomes a lead or customer, and which offers (trials, demos, lead magnets, discounts) it uses. Findings are verbatim quotes and observed facts with URLs, dates and screenshots, set side by side with your own pages and sorted into match, counter or ignore. Use when someone asks to tear down or analyse a competitor, review a rival's website, pricing or funnel, see what a competitor promises or offers, or find what to copy from a competitor's site."
license: MIT
compatibility: "Any AI agent with web fetch. A screenshot or browser tool strengthens the evidence and catches prices that only appear after a toggle; otherwise ask the user for screenshots. Traffic estimates need an SEO data tool and are optional."
metadata:
  title: "Competitor teardown"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, screenshot_page, competitor_research, get_brand_context (Slate MCP); Web research, Screenshot, Semrush and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/competitor-teardown"
  author: "Slate"
  version: "1.0.0"
---

# Competitor teardown

One structured read of a competitor's public front door: what it says and to whom, how it proves it, what it charges, and the path it gives a visitor to become a lead or a customer. Each finding is a verbatim quote or an observed fact with its URL, date and screenshot, kept apart from interpretation. The read ends side by side with your own pages, so the result is a short list of things to match, counter or ignore rather than a description of someone else's website. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Tear down <competitor>", "analyse <competitor>'s website", "what does <rival> promise", "how does <rival> price and package", "what's their funnel", "what offers are they running", "what should we take from <competitor>'s site".
- When a new competitor appears, a rival relaunches its site, or before reworking your homepage, pricing page or launch.
- Not for comparing positioning across several rivals: use `competitive-positioning`.
- Not for watching prices change over time: use `competitor-pricing-tracker`.
- Not for their search rankings (`competitor-seo-analysis`), their ads (`competitor-ad-intelligence`) or their reviews (`competitor-review-mining`).

## What you need

Required:
- **The competitor's domain.** One per teardown; two or three side by side at most.
- **Your own equivalent pages** (homepage, pricing, main landing page) and your ICP in a sentence, for the side by side.

Optional:
- **Landing pages they send paid traffic to**, from ads the user has seen or an ad library export.
- **Focus**: messaging, pricing, funnel or all. Default: all.
- **Screens behind their signup**, only if the user signed up themselves and wants onboarding covered.

## Data and tools

- **In Slate:** Web research reads every page and lists the competitor's sitemap. Screenshot captures pages full length or above the fold as dated evidence. Semrush shows estimated traffic and the pages that bring it, a rough sense of scale. Brand Kit gives your own pages and ICP.
- **With the Slate MCP server:** `web_research` with `action: "sitemap"` on the competitor's sitemap URL (usually `/sitemap.xml`), using `include_string` such as "pricing", "vs" or "customers" to find page types; `action: "scrape"` with `extract_mode: "markdown"` for verbatim copy, or `"json"` with a prompt for structured fields. `screenshot_page` with `screenshot_type: "fullPage"` or `"aboveTheFold"`, and `wait_time` for slow pages. `competitor_research` with `view: "overview"` and `view: "organic_keywords"` for traffic and top keywords. `get_brand_context` for your side.
- **Without Slate:** the agent's web fetch for copy; a browser tool or the user's screenshots for visual evidence and for prices that only appear after a toggle or script. Traffic numbers need Semrush or Ahrefs; skip that step otherwise.

## Procedure

1. **List the pages.** From the sitemap and main navigation pick: homepage, pricing, two or three product pages, use-case or industry pages, customers or case studies, comparison pages, integrations, the demo or signup page, one lead magnet, the changelog. Record each URL. With no public sitemap, follow the navigation links.
2. **Capture evidence.** For each page: the text and a screenshot, with the date. Check the screenshot wherever the fetched text and the visible page could differ (pricing toggles, tabs, content loaded by script). If a page fails, say so and ask for a screenshot; never fill it from memory.
3. **Messaging, verbatim.** For the homepage and main landing page: H1, subhead, primary and secondary CTA text, the first proof element, and the category word they use for themselves. Then four positioning fields, each a quote of 20 words or fewer or "not stated": problem named, audience, outcome promised, mechanism.
4. **Proof.** Count customer logos, named testimonials and case studies with a numeric result (note the strongest). Note customer or usage numbers and whether a source is given, review ratings shown, and security or compliance badges.
5. **Offer and pricing.** Plans and prices exactly as shown with currency, billing unit (seat, usage, flat), annual discount, free plan or trial (length, card required), what's held back for higher tiers, "contact us" tiers, add-ons, guarantees and current promotions.
6. **The funnel, from outside.** For each main entry page: the primary action (sign up, book a demo, contact sales, download), the number of form fields, what happens after submit when it's visible without an account, and the secondary paths (newsletter, lead magnet, webinar, chat). Classify the motion as self-serve, sales-led or hybrid. Never create an account or submit a form with invented details: the post-signup experience comes from the user's own screens or is marked "not observed".
7. **Content and traffic (optional).** Estimated organic traffic and the top pages behind it; the content types they invest in (templates, comparisons, free tools, research); publishing pace from sitemap dates when present.
8. **Side by side.** Run the fixed checklist in `references/teardown-checklist.md` for them and for you: yes or no per item, with evidence.
9. **Verdicts.** For each difference pick one: **match** (they do it, you don't, and it fits your ICP), **counter** (a claim you can beat with proof you already hold), **ignore** (it doesn't fit your buyers). Keep observation, interpretation and action in separate columns, and assign no motives.

## Output

```markdown
## Competitor teardown: <competitor>, checked <date>
Pages read: <URLs>. Failed: <URLs>. Screenshots: <links>.

### In four lines
Positioning difference · strongest proof gap · pricing difference · the first change to make.

### Messaging
| Field | <Competitor> (quote) | You (quote) |
| Problem / Audience / Outcome / Mechanism | | |
| H1 and subhead | | |
| Primary CTA | | |
| First proof | | |

### Proof
| Element | <Competitor> | You |

### Pricing and packaging (as of <date>)
| Plan | Price | Billing unit | Key limits | Free plan or trial | Card required |

### Funnel
| Entry page | Primary action | Form fields | After submit | Motion |

### Checklist (them vs you)
| Item | <Competitor> | You | Evidence |

### Moves
| Difference | Observation (source) | What it means | Verdict | Action |
```

Keep the prose outside tables under 600 words.

## Quality checks

- Every page read is listed with URL and date, and failed pages are named.
- Messaging fields are verbatim quotes or "not stated".
- Prices appear exactly as shown, with currency, billing period and date.
- No account was created and no form was submitted with invented details.
- Observation, interpretation and recommendation sit in separate columns.
- "Not observed" is never written as "doesn't have".
- Each verdict is tied to your ICP.

## Common mistakes

- **Opinions as findings.** "Their headline is weak" isn't a finding. Quote it and say what it leaves out.
- **Filling gaps from memory.** Sites change; a remembered price is worse than "not observed".
- **Missing what scripts load.** Toggles and tabs hide prices from a plain fetch. Check the screenshot.
- **Copying everything.** Match only what fits your buyers; counter where your proof is stronger.
- **Guessing motives.** "They raised prices to go upmarket" is speculation. Record the change itself.

## Related skills

- `competitive-positioning`: compare positions across several rivals.
- `competitor-pricing-tracker`: watch their pricing over time.
- `battlecard-builder`: turn the teardown into a card for sales.
- `competitor-seo-analysis`: why they rank where they do.
- `competitor-ad-intelligence`: the ads that feed their landing pages.
- `pricing-page-copy`: rework your own pricing page with what you learned.
