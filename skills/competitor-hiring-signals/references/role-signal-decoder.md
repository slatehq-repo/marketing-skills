# Role signal decoder

How to read a competitor's open roles, and where to get them as data.

## Public job boards that read as data

Many careers pages are a skin over an applicant tracking system. These public addresses return every open role as JSON, no login needed. Replace `<board>` with the company's board name (visible in the careers page's job links).

| System | Listing page | JSON |
|---|---|---|
| Greenhouse | `boards.greenhouse.io/<board>` or `job-boards.greenhouse.io/<board>` | `https://boards-api.greenhouse.io/v1/boards/<board>/jobs?content=true` |
| Lever | `jobs.lever.co/<board>` | `https://api.lever.co/v0/postings/<board>?mode=json` |
| Ashby | `jobs.ashbyhq.com/<board>` | `https://api.ashbyhq.com/posting-api/job-board/<board>` |

Workable, SmartRecruiters, Personio, Teamtailor and others have public listing pages; read them as pages. If a careers page shows no board at all, use LinkedIn Jobs by hand or a job-board scraper.

## Decoder

| What you see | Likely meaning | Strengthened by |
|---|---|---|
| Sales or support roles in a country where they had none; language requirements; "country manager", "launch our <region> business" | Market entry | Local-language site pages, local currency on pricing, a local office or entity in the news |
| Enterprise account executives, solutions or sales engineers, deal desk, "strategic accounts", security and compliance roles (SOC 2, ISO 27001, FedRAMP), procurement or legal ops | Moving upmarket | An enterprise tier or "contact sales" on pricing, SSO and audit features in the changelog, big-logo case studies |
| Growth product managers, lifecycle and onboarding roles, "self-serve", "product-led", in-product experimentation | Moving to self-serve or lower price points | A free plan or trial appearing, simpler pricing, sign-up replacing "book a demo" |
| "Founding" or first-of-kind product and engineering roles; descriptions naming a capability they don't sell yet | New product line | Waitlists, beta pages, new sitemap sections, conference talks |
| Machine learning, AI research or applied AI engineers naming specific capabilities | AI features on the roadmap | AI pages, changelog entries, announcements |
| Partner, alliances or channel managers, especially naming a platform (a cloud marketplace, a CRM, an agency network) | New channel or partnership | Marketplace listing, integration page, partner directory entry |
| Roles naming one industry ("AE, Healthcare", "Financial Services lead") | Vertical focus | Industry landing pages, industry case studies, compliance pages for that industry |
| Field marketing, events, ABM | High-touch, account-based selling | Event sponsorships, gated research, direct-mail mentions |
| Content, SEO, community, developer relations | Organic and community acquisition | Blog cadence rising, docs and community launches |
| Paid acquisition and performance marketing roles | More paid spend | More ads in the ad libraries |
| Pricing or monetization product roles | Pricing or packaging change coming | Pricing page edits, new add-ons |
| New VP or C-level search (marketing, product, sales) | Strategy reset; messaging and plans often change within 6–12 months of the hire | Leadership announcement, departures |
| Support and success roles growing faster than sales | Retention problems or a larger customer base to serve | Complaint themes in reviews, status page incidents |
| Many roles closed at once, no new ones for a quarter | Freeze or cut | Layoff news, fewer releases, slower blog |

## Tools named in descriptions

Requirements lists show a competitor's own stack: CRM, marketing automation, data warehouse, product analytics, cloud. Useful for integration and partner choices, and for spotting a sales motion (a sales engagement tool plus many SDR roles means outbound at scale).

## Timing rules of thumb

These are typical, not certain; label them as estimates.

- A senior hire takes roughly 2–4 months to fill and another 6–12 months to show up in the market.
- Sales roles in a new region usually mean selling there within two quarters; the first local events and pages often come before the hires start.
- Founding product roles usually mean a beta in 6–12 months.
- Partnership roles naming a platform often precede a marketplace listing or joint announcement by one or two quarters.

## Pitfalls

- **Recruiter postings** on job sites hide the company name; match them only if the description is unmistakable.
- **Reposts** reset the posted date on some boards. Keep the first date you saw a role.
- **Remote roles** listed with a country may be about time zones and payroll, not a market. Look for language, territory or customer words before calling market entry.
- **Backfills**: one sales role in an existing region is usually a replacement, not a plan.
- **Small companies** hire through networks and post little. An empty board at a 20-person competitor means little.

## Snapshot format

Save each run as a table with: competitor, role ID or URL, title, team, locations, seniority, posted date, first seen, last seen, status (open or closed), classification columns, and the telling line. The next run compares on role ID or URL.
