---
name: directory-submissions
description: "Gets a product listed in the directories that matter for it: software review sites (G2, Capterra and similar), SaaS and alternatives directories, AI tool directories, startup launch sites, developer and niche lists, each vetted for real visitors, editorial standards and fit, with one listing kit so every profile states the same facts, copy tailored per directory type, a submission tracker, and checks that each listing went live, links correctly and stays current. Use when someone asks to submit to directories, get listed on G2 or Capterra, list an AI tool, which directories are worth it, startup launch sites, or to clean up after a mass submission."
license: MIT
compatibility: "Any AI agent. Web search and web fetch help to find and vet directories and to check live listings. A person creates the accounts, handles logins, verification emails, captchas, payments and terms, and approves each submission."
metadata:
  title: "Directory submissions"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_citations, competitor_research, query_pages, create_sheet, edit_sheet_rows (Slate MCP); Brand Kit, Web research, Live AI search, AI Tracker, Semrush and Ahrefs, Pages and site analytics and Sheets in the Slate app"
  homepage: "https://slatehq.com/skills/directory-submissions"
  author: "Slate"
  version: "1.0.0"
---

# Directory submissions

Directories pay off in three ways: buyers who browse a category, a consistent public record that search engines and AI assistants read when they describe a product, and the occasional useful link. Most of the hundreds of directories on "submit your startup" lists give none of these: they are empty sites or paid link farms. This skill picks the few that fit the product and its buyers, prepares one listing kit so every profile says the same thing, tailors the copy by directory type instead of pasting one description everywhere, and tracks each listing until it is live, correct and measured. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your product facts and competitors.

## When to use

- "Submit us to directories", "get listed on G2 and Capterra", "list our AI tool", "which directories are worth it", "startup launch sites", "SaaS directories for backlinks", "we submitted to 200 directories, now what".
- At launch, when entering a new category, after a rebrand or pricing change (to update every listing), or when AI answers about the category never mention the product.
- Not for Product Hunt launch day: use `product-hunt-launch`.
- Not for asking customers for reviews once a listing exists: use `review-generation-program`.
- Not for integration marketplaces of partner platforms: use `marketplace-listings`.
- Not for fixing inconsistent facts across profiles you already have: use `entity-consistency-audit`.
- Not for getting into the articles and lists AI engines cite: use `third-party-citation-outreach`.

## What you need

Required:
- **Product facts**: name as written, URL, one-line description, category, pricing model and starting price, free plan or trial, platforms, integrations, founding year, location, a contact email on the product's domain.
- **Assets**: square logo, 3–5 real screenshots, a short demo video if one exists.
- **Buyer and stage**: who buys, and whether the product is pre-launch, newly launched or established.

Ask for, or assume and state:
- **Competitors**: 3–5, to see where they are listed.
- **Existing listings**: where the product already appears, and who owns those accounts.
- **Budget for paid listings**: default none.
- **The person** who will create accounts and approve each submission.

## Data and tools

- **In Slate:** Brand Kit gives product facts, ICP and competitors. Web research finds directories, reads their submission rules and checks live listings. Live AI search shows which directories and lists assistants quote for "best <category> tools"; AI Tracker shows which domains AI engines cite for your tracked prompts. Semrush and Ahrefs give a directory's traffic and authority, and (app only) which directories link to competitors. Pages and site analytics shows visits and key events from each directory. Sheets holds the tracker.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` ("best <category> software", "<competitor> alternatives", "<category> tools directory"), `action: "scrape"` for submission pages and live listings, and `action: "llm_search"` for category questions; `query_citations` with `view: "domains"` for the domains AI engines cite; `competitor_research` with `view: "overview"` for each directory's traffic and authority (uses Semrush credits); `query_pages` with `view: "list"` and `filters.source_medium` (for example `["<directory domain> / referral"]`) for visits from a directory; `create_sheet` and `edit_sheet_rows` for the tracker. Competitors' backlinks aren't available through MCP: use the Slate app.
- **Without Slate:** the agent's web search and fetch, Semrush or Ahrefs for traffic and competitors' backlinks, GA4 for referral visits, a spreadsheet.

## Procedure

1. **Check readiness.** The product works without a password, pricing is visible (or "free during beta" said plainly), privacy and terms pages exist, the contact email is on the product domain, and logo and screenshots are ready. Moderators often review a listing once; don't spend it on a half-built site.
2. **Build the listing kit.** Every fact once, plus copy at the lengths forms ask for: name, tagline under 60 characters, a 160-character summary, a description of about 500 characters, a long description, features, use cases, pricing, categories, tags, a founder note and asset sizes. Facts must match the website exactly, because search engines and AI assistants compare profiles. Template: `references/listing-kit.md`.
3. **Build the candidate list** by type: software review sites (G2, Capterra, GetApp, Software Advice, TrustRadius and category-specific ones); SaaS and alternatives directories (where people search "<competitor> alternative"); AI tool directories (for AI products); startup launch sites (Product Hunt, BetaList, Hacker News "Show HN", Indie Hackers and smaller launch boards); developer lists (GitHub awesome-lists, StackShare, package or agent registries); niche, regional and industry directories and associations. Find candidates from four sources: directories that rank for category and alternatives searches, directories where competitors are listed, domains AI engines cite for category prompts, and the user's own knowledge of the market.
4. **Vet each candidate.** Keep it only if it passes most of: real visitors (a traffic estimate, or it ranks for category searches); human review that rejects off-topic or low-quality submissions; your category exists and competitors are listed; listing pages are indexable and link to the product. Drop sites that sell guaranteed "dofollow" or authority packages, mass "submit to 500 directories" services, sites that require a reciprocal link or badge, and sites with no visitors. Buying listings to pass ranking credit is a link scheme under Google's spam policies; pay only for visibility to buyers, with the user's approval. Checklist: `references/listing-kit.md`.
5. **Tier the keepers.** Tier 1: buyers browse there or AI engines cite it for your category. Tier 2: relevant and smaller. Tier 3: low effort, link and record only. Do Tier 1 first and properly.
6. **Tailor the copy by type**, keeping facts identical. Review sites: use cases, buyer outcomes, and the filters buyers use (company size, industry, integrations). Alternatives directories: what people switch from and why. AI directories: what the AI does, inputs and outputs, data handling and pricing. Launch sites: the story and what's new. Developer lists: a factual one-line in the list's own format. Change the opening sentence and emphasis per site; never paste one long description across dozens of sites, stuff keywords, or claim "best" or "#1" without a source.
7. **Submit in small batches.** Five to ten per sitting. The person creates accounts and handles logins, captchas, verification emails, payments and terms; the agent drafts each form's answers within its character limits and picks categories from the directory's own list (if none fits, skip the directory). The person approves each submission. Log every attempt in the tracker, including skips and rejections.
8. **Verify each live listing.** Open it: name, URL, pricing, category and logo correct; the link reaches the intended page, with UTM tags where the directory allows them, so visits are attributable. Claim the profile where possible (review sites especially) so you can update facts and reply to reviews. Record the link's `rel` value as found; a nofollow link from a directory buyers use is still worth having.
9. **Maintain and measure.** Re-check listings every quarter and after any pricing, naming or positioning change, updating all of them from the kit at once. Measure referral visits and signups per directory, review count and rating on review sites, and whether the directories appear in AI answers for category prompts. After 90 days, stop spending effort on directories that sent nothing, except review sites, where reviews are the point.

## Output

The listing kit, the copy variants by directory type, and the tracker.

```markdown
## Directory plan: <product>, <date>
Readiness: <pass / missing items>. Budget for paid listings: <none / amount, approved by …>.

### Tier 1
| Directory | Type | Why (traffic, AI citations, competitors listed) | Cost | Copy variant | Status |

### Tier 2 and 3
| Directory | Type | Vetting notes | Status |

### Dropped (and why)
- <site>: <sells links / no visitors / no category / requires reciprocal link>
```

Tracker columns: directory, type, tier, submit URL, traffic or authority (source, date), competitors listed, cost, account owner, status (to submit, submitted, live, rejected, needs human, skipped), submitted date, listing URL, link target and `rel`, facts checked date, referral visits, signups, notes.

## Quality checks

- Every kept directory has vetting evidence with a source and date; dropped ones have a reason.
- Listing facts match the website and each other exactly.
- No two Tier 1 listings share the same long description.
- No account, payment or submission happened without the person's approval.
- Every live listing was opened and checked, with the date recorded.
- No paid listing was bought for links.

## Common mistakes

- **Mass submission.** Hundreds of junk listings add risk and nothing else.
- **Paying for link packages.** Paid links meant to pass ranking credit break Google's spam policies; pay for buyers, not links.
- **One description everywhere.** Identical copy gives readers nothing new and looks automated.
- **Unclaimed review profiles.** Outdated pricing and unanswered reviews sit on the pages buyers compare.
- **Facts that drift.** A rename or price change updated on the site but not in 30 listings confuses buyers and AI answers.
- **Measuring by link count.** Measure visits, signups and reviews.

## Related skills

- `product-hunt-launch`: the launch-day plan for Product Hunt.
- `review-generation-program`: get reviews on the review sites you're listed on.
- `marketplace-listings`: partner app marketplaces and integration directories.
- `entity-consistency-audit`: align facts across all existing profiles.
- `third-party-citation-outreach`: get into the lists and articles AI engines cite.
- `ai-citation-gap-finder`: find the cited domains where you're missing.
