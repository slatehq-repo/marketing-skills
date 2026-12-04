---
name: marketplace-listings
description: "Writes and improves listings on app marketplaces and integration directories (HubSpot App Marketplace, Salesforce AppExchange, Shopify App Store, Atlassian Marketplace, Slack Marketplace, Google Workspace Marketplace, Microsoft AppSource, Chrome Web Store, Zapier, cloud marketplaces such as AWS, and partners' own integration pages), field by field: name, tagline, short and long description, feature bullets, the data the integration syncs, screenshots, video, categories, search terms, pricing, requirements, permissions, support, privacy and security, written in the host platform's vocabulary and within its rules. Adds a category teardown, a pre-submission check, a review and ranking plan, install tracking and a maintenance cadence. Use when someone asks to list an app or integration on a marketplace, write or improve an AppExchange, HubSpot, Shopify or Slack listing, get more installs from a marketplace, or send listing copy for a partner's integrations page."
license: MIT
compatibility: "Any AI agent. Web search and page reading help to study the category's top listings; some marketplaces block automated fetches, so a browser or pasted pages may be needed. Install numbers come from each marketplace's partner dashboard."
metadata:
  title: "Marketplace listings"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, query_pages (Slate MCP); Brand Kit, Web research, Artifacts and Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketplace-listings"
  author: "Slate"
  version: "1.0.0"
---

# Marketplace listings

Writes a marketplace or integration-directory listing for the person who will find it: an admin inside the host product, searching in that product's words for a fix to a problem in that product. It studies the category's top listings first, fills every field within the host's current limits and rules, shows the integration working in the first screenshot, spells out exactly what data moves and what permissions it needs, and plans the reviews, tracking and updates that decide ranking over time. Listings written like a homepage ("the all-in-one platform for growth") lose to listings that say "Sync HubSpot deals to <product> and see pipeline by campaign". In [Slate](https://slatehq.com) it also reads your Brand Kit, so the listing starts from your positioning, and web research reads competitors' listings for you.

## When to use

- "List our app on the HubSpot marketplace", "write our AppExchange listing", "Shopify App Store listing", "improve our marketplace listing", "why don't we get installs from the marketplace", "the partner wants copy for their integrations page", "Zapier app description", "Chrome extension store listing".
- Software that plugs into another platform: CRM, ecommerce, collaboration, productivity, developer and cloud marketplaces, integration platforms, and partners' integration directories.
- Not for review sites and SaaS or AI directories (G2, Capterra, launch directories): use `directory-submissions`.
- Not for mobile app stores (App Store, Google Play): use `app-store-optimization`.
- Not for the integration pages on your own site: use `integration-pages-at-scale`.

## What you need

Required:
- **The integration**: what it does for the host's user, the data it reads and writes (objects, direction, frequency), setup steps, and the permissions or scopes it requests.
- **The marketplace(s)** and the listing type: public app, partner directory entry, integration-platform app.
- **Pricing**: whether the integration is free, needs a paid plan of yours, or is sold through the marketplace.

Ask for, or assume and state:
- **The host's current listing guidelines** and field limits. If not supplied, read them from the marketplace's partner documentation before writing; never rely on remembered limits.
- **Screenshots and video** that exist, and whether they show the integration inside the host's interface.
- **Proof**: customers using the integration, review counts and ratings, certifications or badges actually earned, security documents (SOC 2 report, DPA).
- **Support**: URL, email, hours, response time, documentation, status page.
- **Competing listings** in the category. If missing, find them in step 2.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience, products and differentiators. Web research reads competitors' listings, the marketplace's guidelines and its category pages, and runs Google searches for listings that rank for your terms. Artifacts holds the field table and drafts for review. Pages and site analytics shows visits and signups that arrive from marketplace referrals, by landing page.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` (`url`, `extract_mode: "markdown"`) for listings and guidelines, and `action: "google_search"` (`query`, for example `site:<marketplace domain> <category term>`); `create_artifact` (`title`, `content_text`) for the listing pack; `query_pages` with `view: "list"`, a `date_range` and `filters.source_medium` set to the marketplace's referral values to measure traffic.
- **Without Slate:** the marketplace pages read in a browser or pasted, the partner dashboard for views and installs, GA4 for referral traffic. Marketplace search rankings, listing views and installs exist only in each marketplace's partner dashboard.

## Procedure

1. **Record the rules first.** Copy the marketplace's current field list, character limits, image specs and content rules into the field table (template in `references/listing-fields.md`). Note the review steps that gate publishing and plan time for them: Salesforce AppExchange requires a security review for apps that access customer data, Google Workspace apps that ask for sensitive scopes need OAuth verification, Shopify reviews every app before it's listed, and some marketplaces (HubSpot among them) require a minimum number of active installs before listing or certification.
2. **Tear down the category.** Open the top 5–10 listings in your target category and the results for 3–5 searches a buyer would type in the marketplace. Note each one's name pattern, tagline, first screenshot, review count and rating, what they all claim, and what none of them says. The gap is your angle.
3. **Write in the host's words.** The reader is inside the host product: use its objects and jobs (contacts, deals and workflows in a CRM; orders, products and storefront in ecommerce; issues and projects in Jira; channels and messages in Slack). Lead with what changes for that user in that product.
4. **Fill every field** using the field-by-field guide in the reference: name, tagline, short description, long description (problem, what it does, what syncs, who it's for, setup, pricing, support), 3–6 feature bullets starting with a verb and naming host objects, a data-sync table, 4–6 screenshots with captions (the first shows the integration working inside the host), a 60–120 second video from install to first result, categories, search terms where the marketplace has a field for them, pricing, requirements (host plan or edition, admin rights, your account), each permission in plain words with the reason, support details, privacy policy, terms, DPA and real certifications only.
5. **Check against the rules** before submitting: no unverifiable superlatives ("#1", "best"), no competitor names, no host trademark misuse (Shopify, for example, doesn't allow its name in an app's name), no implied endorsement ("official", "certified") without the badge, no testimonials or prices in screenshots where the marketplace forbids them, permissions that match what the app requests. Run the pre-submission checklist in the reference.
6. **Track installs to a source.** Marketplaces often allow one website link and may drop UTM parameters. Use a distinct install or signup URL per marketplace, a `ref` parameter or a state value in the install flow, a listing-specific landing page, and a "where did you find us" option at signup. Record the partner dashboard's views, install clicks, installs and uninstalls monthly.
7. **Plan reviews and ranking.** Ask every active user the same way after their first success with the integration (first sync, first automation run), not at install. Don't pay or reward reviews where the marketplace forbids it, and don't ask only happy users; several platforms' rules ban that filtering. Reply to every review within a week, including the critical ones, with the fix or the workaround.
8. **Maintain.** Review the listing quarterly and after every release: update screenshots when the interface changes, add new capabilities to the bullets, refresh the "what syncs" table, keep certifications current, and mirror changes on your own integration page.
9. **For a partner's own integration page**, send a copy pack: one-line description (under 20 words), a 50–80 word description, 3 use cases, setup steps, logo files, 2–3 screenshots, category, the link to your integration page, and a support contact. Match their page's format and length.

## Output

```markdown
## Marketplace listing: <product> on <marketplace>, <date>
Rules read from: <guideline URL>, <date>. Review steps before publishing: <…>.

### Category teardown
| Listing | Name pattern | Tagline | First screenshot | Reviews / rating | Claims | Gap |

### Listing fields
| Field | Limit | Draft | Characters | Rule check |

### Data synced
| Host object | Direction | Frequency | Notes |

### Screenshots and video
| # | Shows | Caption |

### Permissions
| Scope or permission | Why it's needed, in plain words |

### Tracking, reviews and maintenance
<install URL or parameter, review ask moment and wording, update cadence>
```

## Quality checks

- Every field is within the limit recorded from the marketplace's current guidelines, with the guideline URL and date.
- The tagline and first bullet use the host product's vocabulary and name a result for its user.
- The first screenshot shows the integration working inside the host's interface.
- The data-sync table and permissions list match what the app actually does and requests.
- No superlative, competitor name, endorsement claim or certification that can't be verified.
- Install tracking is set per marketplace, and the review ask happens after a success moment.
- Nothing in the listing promises a feature that isn't shipped.

## Common mistakes

- **Pasting the homepage.** "The all-in-one growth platform" means nothing to an admin searching for a fix inside their CRM. Describe the integration's job in the host's words.
- **Logo and dashboard screenshots.** Show the integration in the host product, producing a result, with a caption.
- **Hiding what it touches.** Vague permissions and no sync details lose security-minded admins and slow approval.
- **Guessing limits.** Field limits and rules change; read the current guidelines every time.
- **Launch and forget.** Stale screenshots and an outdated feature list lose ranking and trust; review quarterly.
- **Asking for reviews at install.** Users haven't seen value yet. Ask after the first success.

## Related skills

- `integration-pages-at-scale`: the matching pages on your own site.
- `directory-submissions`: review sites, SaaS and AI directories.
- `app-store-optimization`: mobile app store listings.
- `co-marketing-plan`: a launch campaign with the host or partner.
- `review-generation-program`: a steady flow of reviews from active users.
- `utm-governance`: naming for marketplace links.
