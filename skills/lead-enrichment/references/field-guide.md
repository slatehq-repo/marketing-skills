# Field guide for lead enrichment

Read this when choosing fields (step 1) and writing extraction prompts (step 4). "Web research" means the company's own pages, Google results and public news, read with web research or the agent's web fetch. "Provider" means a dedicated B2B data, email-finding or technographics service: these fields are not in Slate.

## Core sets by purpose

| Purpose | Core fields |
|---|---|
| Outreach | Description, category, segment served, HQ country, recent news, contact title and role match; work email from a provider |
| Account tiering | Category, segment served, business model, sales motion, HQ country, regions served, ICP fit |
| Lead scoring | Category, segment served, sales motion, open roles in relevant teams, ICP fit |
| Routing | HQ country, regions served, segment served; headcount band from a provider if territories use it |
| Personalisation | Description, recent news, customer segments named, tools they say they use |

## Company fields

| Field | Definition and allowed values | How to fill | Notes |
|---|---|---|---|
| Domain | Normalised primary domain | Input, then check redirects | If the site redirects to another domain, record both |
| Company name | Name as shown on the site | Web research: homepage, footer | Keep legal name apart if needed |
| Description | One sentence: what they sell, to whom | Web research: homepage, about page | Their words, shortened; no adjectives added |
| Category | One value from your own list | Web research, classified by the AI column | Give the list in the prompt; "other" and "unknown" allowed |
| Business model | B2B, B2C, both | Web research | Signs: pricing for teams, "book a demo", consumer checkout |
| Sales motion | Self-serve, sales-led, both | Web research: pricing page | Public prices with signup = self-serve; "contact sales" only = sales-led |
| Pricing published | Yes, no; starting price and unit if public | Web research: pricing page | Record currency and billing period as shown |
| HQ country | ISO country code | Web research: contact, legal or imprint, privacy pages | Imprint and privacy pages are the most reliable |
| Regions served | Countries or languages | Web research: locale switcher, regional sites, office pages | |
| Segments served | Small business, mid-market, enterprise, public sector, or named industries | Web research: customer logos, case studies, solutions pages | Name the page used |
| Open roles | Count by team, with careers URL | Web research: careers page or its public job board | Count roles, not postings per city |
| Recent news | Event, date, link, within the last 90 days | Web research: Google search, newsroom, blog | Funding, launch, leadership change, acquisition |
| Tools they state | Named tools and partners | Web research: integrations, partner and job pages | Only what they state; detection needs a provider |
| ICP fit | Fit, partial, no fit, with the rule that decided | Rules applied to the fields above | Your rules, written in the prompt |
| Headcount and growth | Employee band, change over 6–12 months | Provider | A team page or "we're 40 people" line is a low-confidence hint only |
| Revenue | Range | Provider; filings for public companies | Never estimate from headcount |
| Funding total | Amount raised to date | Provider or funding database | Press releases give single rounds, not totals |
| Detected tech stack | Tools found in site code | Technographics provider | Page text extraction doesn't see scripts reliably |
| Industry codes | SIC, NAICS | Provider | |

## Person fields

| Field | How to fill | Notes |
|---|---|---|
| Name and title on the company site | Web research: team, about, press and speaker pages | Record the page and its date; titles go stale |
| Role match | AI column classifying the title against your buyer roles | Seniority: C-level, VP, director, manager, individual contributor. Department from the title |
| Role exists at the company | Web research: team page, job posts, press | "Has a head of content" is often enough to route |
| Work email | Provider: finder plus verification | Never guess a pattern. Never collect personal emails |
| Direct phone or mobile | Provider | Never from scraped pages or personal profiles |
| LinkedIn profile data (title, start date, job changes) | Provider or the user's own export | Not in Slate. Never scrape LinkedIn pages. A profile URL from Google results is "unverified" until name, company and title all match |

## Confidence levels

| Level | Rule |
|---|---|
| High | Stated on the company's own site or a primary source (press release, filing), checked within the last 12 months |
| Medium | A reputable third party (news article, established directory), or two consistent signals pointing the same way |
| Low | One indirect signal, or a source older than 12 months. Keep the value, flag it, don't route or personalise on it |
| Unknown | Not found. Never written as "no" or "none" |

## Prompt pattern for an AI column

```text
Input: {domain}.
Task: find <field> for this company.
Read, in order: the homepage, /about, /pricing, /contact and the legal or imprint page. Use other sites only if these are silent.
Answer only from what a page states. Allowed values: <list>.
Return JSON: {"value": ..., "source_url": ..., "evidence": "<quoted line, under 25 words>", "confidence": "high|medium|low|unknown"}.
If no page states it, return {"value": "unknown", "confidence": "unknown"}.
Never infer from the company name. Never return an email address or phone number.
```

## Data protection

- Collect business contact data only, for a stated purpose, and keep the source and date of each value so you can answer "where did you get my data?".
- Apply suppression and opt-outs before enrichment, not after.
- Never collect sensitive personal data (health, religion, politics, family, finances) even when a page shows it.
- Rules differ by country (GDPR in the EU and UK, CAN-SPAM and state laws in the US, CASL in Canada): flag the question to the user's legal owner rather than deciding it.
