---
name: amazon-listing-optimizer
description: "Rewrites an Amazon product listing (title, five bullets, backend search terms, description and A+ content plan) from three sources: the searches that convert, the words competitors' top listings use, and what buyers praise and complain about in reviews. Every line traces to a keyword, a buyer reason or an objection, stays inside Amazon's listing rules, and claims only what the product can back. Use when someone asks to optimise an Amazon listing, rewrite Amazon titles or bullets, write A+ content, improve conversion on Amazon, beat competitor listings, or mine reviews for listing copy. Needs Amazon listing and review data: connect a scraper or Amazon's APIs, or paste the listings and reviews."
license: MIT
compatibility: "Needs Amazon data: competitor listings and reviews (a product data API, a scraper, or text pasted from the product pages) and ideally the seller's own Brand Analytics and Sponsored Products search term reports. Slate holds brand facts and can tag reviews in bulk, but has no Amazon data yet."
metadata:
  title: "Amazon listing optimizer"
  category: "SEO: local, ecommerce and programmatic"
  requires: "data"
  data-needed: "Amazon data (scraper or API)"
  slate-tools: "get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, keyword_research (Slate MCP); Brand Kit and Sheets in the Slate app. Amazon data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/amazon-listing-optimizer"
  author: "Slate"
  version: "1.0.0"
---

# Amazon listing optimizer

Rewrites an Amazon listing so it is found for the searches that sell and convinces the shopper who lands on it. It builds a keyword map from the searches that already convert and from what the top competing listings cover, mines reviews (yours and competitors') for the reasons people buy and the reasons they return, and writes a title, bullets, backend terms and an A+ plan where every line has a job: rank for a term, answer a buying reason or settle an objection. A generic rewrite stuffs keywords into the title; this one keeps the copy inside Amazon's rules and makes no claim the product can't back.

> **Needs live data.** Amazon listing and review data (competitor titles, bullets, A+ content, ratings and review text) doesn't come with your AI agent and blocks plain web fetches. Connect a scraper or the platform's API, or paste an export.

## When to use

- "Optimise our Amazon listing", "rewrite the title and bullets", "write A+ content", "our conversion rate on Amazon is low", "make our listing beat <competitor>", "what do reviews say we should fix in the copy", "launch listing for a new product".
- A new listing before launch, an existing one losing sessions or conversion, or a range of listings that need a consistent pattern.
- Not for the store's own website product pages: use `ecommerce-seo`.
- Not for Amazon ads structure and bids: out of scope here; the search term report is only used as keyword evidence.
- Not for a review program: use `review-generation-program`.

## What you need

Required:
- **The product**: ASIN or draft listing, the marketplace (amazon.com, .co.uk, .de …), the category.
- **Product facts**: materials, dimensions, quantities, compatibility, certifications, what's in the box. Each fact marked verified, to confirm, or not claimable.
- **Competitor listings and reviews**: 5–10 ASINs that rank on page one for the main searches, with their copy and their reviews (export, scraper or pasted text).

Ask for, or assume and state:
- **Your own reviews and customer questions**, and returns reasons if the seller has them.
- **Brand Analytics** (Search Query Performance, Top Search Terms) if the brand is registered, and the **Sponsored Products search term report** for the last 60–90 days: the strongest evidence of which searches convert.
- **Brand Registry status**: A+ content and listing experiments need it.
- **Claims rules**: regulated category (supplements, cosmetics, children's products), words the brand or legal team won't use.

## Data and tools

- **In Slate:** Amazon listings, reviews and search data aren't in Slate yet. Brand Kit holds the brand's voice, product facts and claims to avoid. Sheets can hold hundreds of pasted or exported reviews and tag each one (buying reason, complaint, question, use case) with an AI column, which makes step 3 fast and countable. Semrush gives Google search demand for the product terms: useful for the brand's own site, a weak proxy for Amazon demand, so label it if used.
- **With the Slate MCP server:** Amazon data isn't available through MCP. `get_brand_context` for voice and facts. Load reviews with `import_csv_to_sheet`, add a tagging column with `manage_sheet_columns`, run it with `execute_sheet` (pilot 20 rows first) and read the tags with `get_sheet_rows`. `keyword_research` with `view: "overview"` for Google demand, labelled as Google, not Amazon.
- **Without Slate:** Seller Central for your own listing, Brand Analytics and the search term report; a product data API or scraper for competitor listings and reviews; Amazon's search box suggestions for phrasing; an Amazon keyword tool for estimated search volume (estimates, not Amazon's numbers). Pasting competitor copy and reviews by hand works for one listing.

## Procedure

1. **Build the fact sheet.** Every attribute and claim, marked verified (with the source), to confirm, or not claimable. Nothing outside "verified" goes into the copy. Regulated claims (health, safety, eco, "made in") need documentation.
2. **Build the keyword map.** Gather terms from: your search term report (terms with orders first), Brand Analytics, the top 5–10 competitor titles and bullets (count how many of them use each term), the search box suggestions for the main phrases, and the words buyers use in reviews. Merge variants. Tier them:
   - **Title**: the 2–4 terms that describe what the product is and carry the most converting demand.
   - **Bullets**: the next 8–15 terms, at most two per bullet, in natural sentences.
   - **Backend**: synonyms, spelling variants, other-language terms used in the marketplace, uses and audiences not in the visible copy.
   - **Drop**: competitor brand names, irrelevant terms, terms for features the product lacks.
3. **Mine the reviews.** Tag each review of yours and of the top competitors: buying reasons (what pleased people), complaints, questions and misunderstandings (sizing, compatibility, what's included), and use cases. Count each theme. The top 5 buying reasons and the top 3–5 objections drive the bullets and A+. A competitor's frequent complaint that your product doesn't share is a bullet.
4. **Write the title.** Brand, product type, the key attribute or two, then size, count or variant. Inside the category's character limit, no promotional words ("best", "sale"), no repeated words, nothing the shopper can't verify. The first 70–80 characters must make sense alone: mobile results cut the rest. Rules in `references/listing-rules.md`.
5. **Write five bullets.** One buying reason each, in order of how often reviews mention it. Each opens with a short label, then the benefit, then the proof (the spec, test or material) and, where it fits, the objection it settles. Use the tier-2 terms naturally. No guarantees, prices, shipping promises or competitor names.
6. **Write the backend search terms.** Within the byte limit for the marketplace, no words already in the title or bullets, no punctuation, no competitor brands, no ASINs, no "new" or "best".
7. **Plan the A+ content** (Brand Registry). Modules mapped to the review themes: a brand and product story, a feature module per top buying reason, a "what's in the box" or size guide for the top misunderstanding, a comparison chart of your own products to help shoppers pick the right one. Write the text and an image brief per module. A+ is conversion content; don't rely on it for keyword ranking.
8. **Brief the images.** Main image to Amazon's main-image rules; the other slots each answer a buying reason or objection (scale shot, in use, what's included, key spec callouts).
9. **Check before and after.** Coverage of title-tier and bullet-tier terms; buying reasons and objections covered; every claim on the verified list; rules passed. Show the old and new side by side.
10. **Test and read results.** With Brand Registry, test the title, main image, bullets or A+ with Amazon's Manage Your Experiments, one element at a time, for the length it recommends. Otherwise change one element and compare sessions and unit session percentage for four weeks before and after, noting price changes, stock-outs and ad changes that blur the reading.

## Output

```markdown
## Listing rewrite: <product>, <marketplace>, <date>
Sources: <reports, competitor ASINs, review counts>, pulled <date>.

### Keyword map
| Term | Tier (title / bullets / backend / dropped) | Evidence (orders, competitors using it, reviews) |

### Review themes
| Theme | Type (reason / complaint / question / use) | Mentions (yours) | Mentions (competitors) | Where it goes |

### New listing
Title (<n> characters):
Bullets 1–5:
Backend search terms (<n> bytes):
Description:

### A+ plan
| Module | Theme it answers | Headline | Body | Image brief |

### Before and after
| Check | Before | After |

### Claims to confirm
- <claim>: <what proof is needed>
```

## Quality checks

- Every claim in the copy is on the verified list; anything else sits under "Claims to confirm".
- Every keyword's tier has evidence: orders, competitor usage or review language.
- Title, bullets and backend terms pass the rules in the reference for this marketplace and category.
- The top five buying reasons and top three objections each appear somewhere in the listing.
- No competitor brand names in visible copy or backend terms.
- Review theme counts come from the reviews read, with the number of reviews stated.

## Common mistakes

- **Stuffing the title.** Long keyword lists hurt click-through, break the title rules and can get the listing suppressed.
- **Writing features without the reason.** "600D polyester" means nothing until it says "survives being dragged across concrete".
- **Ignoring competitors' one-star reviews.** They list the promises a better product can make.
- **Repeating title words in the backend.** It wastes the byte limit; add new terms instead.
- **Claims the product can't back.** "BPA-free" or "waterproof" without proof invites returns, bad reviews and listing removal.
- **Changing everything at once.** If title, images and price change in the same week, nobody can say what worked.

## Related skills

- `ecommerce-seo`: the same products on your own store.
- `competitor-review-mining`: a deeper review analysis across the category.
- `review-voc-mining`: your own customers' words for copy beyond Amazon.
- `review-generation-program`: more reviews, within policy.
- `ab-test-designer`: designing a clean test when Amazon's experiments aren't available.
