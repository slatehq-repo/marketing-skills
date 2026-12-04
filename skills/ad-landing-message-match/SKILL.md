---
name: ad-landing-message-match
description: "Checks each ad's promise against the landing page it sends people to: offer and terms, price, promise, audience, proof, call to action, keyword and visuals, compared element by element on the page's first screen. Each ad and page pair is marked match, drift or break per element and weighted by spend, with the exact fix (change the ad or change the page). Works for Google, Meta and LinkedIn ads. Use when someone asks for a message match check, whether ads match their landing pages, why ads get clicks but few conversions, about a below-average landing page experience in Google Ads, or for a pre-launch check of ads and pages."
license: MIT
compatibility: "Any AI agent with web fetch; a screenshot tool shows the first screen the way visitors see it. Ads come from the ad platform's export or are pasted by the user."
metadata:
  title: "Ad and landing page message match"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, screenshot_page, import_csv_to_sheet (Slate MCP); Web research, Screenshot, Sheets and Google Ads in the Slate app"
  homepage: "https://slatehq.com/skills/ad-landing-message-match"
  author: "Slate"
  version: "1.0.0"
---

# Ad and landing page message match

Checks every ad against the page it sends people to, the way a person who just clicked sees it: does the first screen repeat the promise, show the offer on the same terms, speak to the same person and ask for the same next step? Each ad and page pair is compared element by element (offer, price, promise, audience, proof, call to action, keyword, visuals), marked match, drift or break, and weighted by spend, so the fixes that save the most money come first. A page-only conversion audit can pass a page that is good for a different ad; this judges the pair.

## When to use

- "Check message match", "do our ads match the landing pages?", "high CTR but low conversion rate", "Google says landing page experience is below average", "pre-launch check of ads and pages", "we send every ad to the homepage".
- Before launching a campaign, after rewriting ads or pages, and monthly for the pairs that carry most of the spend.
- Not for a full conversion audit of one page: use `page-cro-audit`.
- Not for writing the page: use `landing-page-copy`.
- Not for policy and claims checks: use `ad-claims-compliance-check`.
- Not for form friction on its own: use `form-cro`.

## What you need

Required:
- **The ads**: their text (headlines, descriptions or primary text), any on-image or on-screen text, and each ad's final URL. From an export (a Google Ads ad report with final URLs, a Meta Ads Manager export at ad level with body, headline and website URL, a LinkedIn Campaign Manager ad export) or pasted.

Ask for, or assume and state:
- **Performance per ad** for the last 30 days: spend, clicks, conversions, conversion rate. Default: none; pairs are then ordered by the user's priority.
- **What sits behind each ad**: the keyword theme and search terms (search) or the audience (social).
- **The conversion goal** on each page.
- **Device split.** Default: check the phone view first; most paid social clicks come from phones.
- **Dynamic pages**: parameters or testing tools that change the page per ad or per visitor.

## Data and tools

- **In Slate:** Google Ads (app only) gives your Google ads with headlines, descriptions and final URLs, with clicks, conversions and conversion rate per ad and keyword, and the search terms behind them. Web research reads each landing page's text; Screenshot captures the first screen and the full page as dated evidence. Sheets hold the pair list. Meta and LinkedIn ads aren't connected to Slate: bring their exports.
- **With the Slate MCP server:** `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "main headline, subheadline, offer and its terms, price and billing period, primary call to action, form fields, proof shown, who the page addresses"; `screenshot_page` with `screenshot_type: "aboveTheFold"` for the first screen and `"fullPage"` for the rest (a desktop-width capture: check the phone view in a browser or ask for a phone screenshot); `import_csv_to_sheet` to load the ad export. Google Ads data isn't available through MCP yet; use the Slate app or an export.
- **Without Slate:** the agent's web fetch (it can miss text rendered by scripts, so confirm with a screenshot), a browser at phone width for screenshots, and the ad platform exports.

## Procedure

1. **Build the pair list.** One row per ad with its final URL. Strip tracking parameters (`utm_*`, `gclid`, `fbclid`) but keep any that change the page (plan, variant, dynamic headline). Deduplicate pages and keep the link back to every ad. Order pairs by spend and check the pairs carrying 80% of spend first.
2. **Extract each ad's promise** into fields: who it calls out, the problem, the promised outcome, the offer and its terms (price, discount, trial length, "free", end date), any number or claim, the CTA verb, the main visual (product, person, colours), and for search, the keyword theme.
3. **Capture the page's first screen** on phone and on desktop. Record the headline, subheadline, hero visual and primary CTA text; whether the offer and price show without scrolling; proof near the top; the form fields; anything covering the page (cookie banner, pop-up, chat widget); and whether it is a generic page (home, product overview) rather than one built for this offer.
4. **Compare element by element** using the decision rules below. Each element gets match, drift or break, with both texts quoted.
5. **Grade each pair by its worst element**: one break makes the pair a break. Priority = share of spend × severity (break 3, drift 1, match 0).
6. **Choose the fix direction.** Change the ad when the page is right and serves many ads. Change the page, build a variant or add a dynamic headline when the ad's promise is what wins the clicks. Write the replacement text, not "improve the headline".
7. **Read the numbers when you have them.** Pairs with CTR above the account median and conversion rate below it are the strongest sign of a mismatch. Before blaming the page, check tracking: the conversion fires on this page, and analytics sees the same conversions as the ad platform.
8. **Recheck after the fix** with a fresh capture, and run the check again whenever offers, pages or ads change.

## Decision rules

| Element | Match | Drift | Break |
|---|---|---|---|
| Offer and terms | Same offer, same terms, on the first screen | Same offer; terms only further down | Offer missing, different, expired, or on worse terms |
| Price | Same amount, currency and billing period | Price only after scrolling or a click | A different amount or period ("from $9" in the ad, $19 on the page) |
| Promise | Headline restates the ad's promise in the same or near words | Related benefit in different words | A different topic or a generic brand line |
| Audience | Page speaks to the group the ad called out | Page speaks to everyone | Page speaks to a different group |
| Call to action | Same next step as the ad | Same step, behind a competing CTA | A bigger, different step (the ad offers a template; the page asks for a demo) |
| Proof | The ad's number or claim is shown, with its source | Claim shown without a source | Claim missing or contradicted |
| Keyword (search) | The keyword theme's main words in the headline or subheadline | Only in body text | Absent |
| Visuals | Same product, screen or colours | Different but on brand | Looks like another company's page |
| Destination | A page built for this offer | A category page with the offer visible | The homepage, or a page that never mentions the offer |

## Output

```markdown
## Ad and landing page message match: <account>, <date>
Pairs checked: <n>, covering <x%> of spend (<period>). Captures: <date>, phone and desktop.

### Summary
<3–5 sentences: number of breaks, the costliest one, and the pattern, e.g. "every Meta ad promises a free audit; the page sells a demo">

### Pairs
| Priority | Ad (platform, name) | Page | Offer | Price | Promise | Audience | CTA | Proof | Keyword | Visuals | Grade | Spend share |

### Fixes, in order
1. <pair>: <element> is a <break/drift>. Ad: "<…>". Page: "<…>". Fix: change the <ad/page> to "<exact text>".

### Not checked
- <page>: <did not load / blocked / behind a login>
```

## Quality checks

- Every verdict quotes the ad's words and the page's words side by side.
- The page was seen at phone width, or the report says it wasn't.
- Tracking parameters were stripped and routing parameters kept.
- Each fix says which side changes and gives the exact new text.
- Spend shares come from the export with its period; nothing is estimated.
- Pages that failed to load or render are listed, not silently skipped.

## Common mistakes

- **Judging the page alone.** A strong page for the wrong promise still loses the click.
- **Reading only the HTML.** Headlines swapped by testing tools, prices set by location and text rendered by scripts don't show in a plain fetch; look at a capture.
- **Treating terms as small print.** "Free" in the ad and a card form on the page is a break, not a detail.
- **Fixing everything at once.** Start with the pairs that carry the spend.
- **Blaming the page for a tracking fault.** A page with clicks and zero conversions may simply not be firing the conversion.
- **One page for every ad group.** Different promises need different first screens, even if the rest of the page is shared.

## Related skills

- `landing-page-copy`: rewrite a page whose first screen breaks the match.
- `page-cro-audit`: the full conversion audit once the match is fixed.
- `ad-claims-compliance-check`: claims and policy for the ads and the page.
- `responsive-search-ads`: rewrite search ads to match their pages.
- `meta-ads-creative-concepts`: Meta concepts that start from what the page delivers.
- `linkedin-ads-plan`: LinkedIn offers and destinations by stage.
