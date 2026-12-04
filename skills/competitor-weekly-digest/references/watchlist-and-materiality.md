# Watchlist and materiality rules

## Watchlist per competitor

| Source | Where to find it | What to save in the snapshot | Change worth noting |
|---|---|---|---|
| Sitemap | `/robots.txt` (Sitemap line) or `/sitemap.xml`; sitemap index files list several | Full URL list with the date | New or removed URLs, grouped by folder |
| Pricing page | `/pricing` or the pricing link in the main menu | Plan names, prices, billing periods, limits, free plan or trial, "contact sales" tiers | Any edit to the above |
| Homepage | The root URL | Headline, subheadline, main call to action, customer logos shown | Headline or call-to-action change; new audience named |
| Product index | Features, platform or product menu | List of product and feature pages | New product or feature area |
| Changelog | `/changelog`, `/releases`, "What's new", docs release notes | The five latest entries with dates | Entries dated in the week |
| Blog | `/blog`, `/resources` | The five latest posts with dates | Posts dated in the week; series aimed at your topics |
| Newsroom | `/press`, `/news`, `/newsroom` | The five latest items with dates | Items dated in the week |
| Careers | Careers page or job board | Open-role count; senior roles | Count up or down 20% or more; new senior role |
| News search | Google search on the name plus action words | Nothing; dated results only | Results dated in the week from a primary source |
| AI Tracker | Your tracked prompts | Each competitor's share of voice for the week | Change of 5 points or more with enough answers behind it |
| Auction insights | Your Google Ads account | Impression share and overlap rate per competitor | Up or down 10 points or more; a new competitor |

Folders in the sitemap that matter most: `/vs/`, `/compare/`, `/alternatives/` (comparison pages, check whether they name you), `/integrations/`, `/customers/` or `/case-studies/`, `/solutions/` or `/industries/` (new segments), `/lp/` or `/campaign/` (paid campaigns), a new top-level folder (new product).

## Materiality

| Rating | Rule | Examples |
|---|---|---|
| **Material** | Changes a deal, a price comparison or a plan within a quarter | Price or packaging change; a launch that overlaps your core product; a page or campaign that names you; funding round or acquisition; a new chief executive, or a new head of marketing, product or sales; a partnership with a platform your buyers use; a homepage repositioning toward your segment; a new competitor or a 10-point impression share jump in your auctions on core terms |
| **Notable** | Worth knowing; may become material | Feature releases outside your core; content aimed at your topics; a new integration; events and sponsorships; a hiring burst; a new comparison page that doesn't name you; AI share-of-voice change of 5 points or more |
| **Noise** | No action likely | Routine posts, minor fixes, small copy edits, routine hiring, reposted press |

Adjust the rules once with the owner: a company selling to enterprises may treat any new security certification as material; a company competing on price treats every pricing edit as material.

Anything that names your brand, or targets your core segment by name, is at least notable.

## Verifying a material item

1. Open the source page itself, not a summary of it.
2. Confirm the date falls in the week covered.
3. Copy the exact changed wording or numbers, before and after.
4. For news, find the primary source (the company's own announcement or a named report); one outlet citing "sources" is a rumour until confirmed.
5. Keep a screenshot of pricing and homepage changes; pages change again.

## Alerts

- Only for material items that someone should act on before the next digest.
- One alert per item: what changed (one sentence), the link, the suggested action and owner. Under about 600 characters.
- At most three in a week. If there are more, send one alert pointing to the digest.
- Never alert twice for the same fact; if it changes again, say what's new.

## Quiet weeks

A quiet week is good news and should read in ten seconds:

```markdown
## Competitor digest: week of <date>
No material changes. Notable: <one line or "none">.
Checked <n> sources across <competitors>; couldn't check: <source or "none">.
```

## Monthly extras

Once a month, add one line per competitor from the sources the weekly read doesn't cover: their ads (`competitor-ad-intelligence`), social posts (`competitor-social-audit`) and open roles in detail (`competitor-hiring-signals`). These come from manual checks or outside tools; that data isn't in Slate yet.
