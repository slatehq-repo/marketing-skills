---
name: brand-consistency-across-channels
description: "Compares how the brand reads on its website, LinkedIn page, G2 and Capterra profiles, directories, marketplaces, social bios and founder profiles against the agreed positioning, messaging and voice: category, one-liner, audience, claims and numbers, product and plan names, tone and visuals. It classifies each difference as fine, drift, contradiction, outdated or unsupported, ranks them by how many buyers see them, and writes the replacement text for each field within the platform's limits. Use when someone asks whether our brand is consistent across channels, to audit our profiles, why prospects describe us differently, or to update everything after a repositioning, rename or rebrand. Needs LinkedIn and G2 profile data: connect a scraper or the platform's API, or paste the profile text."
license: MIT
compatibility: "Needs the text of LinkedIn, G2 and other platform profiles: a scraper, the platform's API, or pasted text and screenshots. The website and many directories can be read with web fetch. Slate's Brand Kit supplies the reference messaging; LinkedIn and G2 data are not in Slate yet."
metadata:
  title: "Brand consistency across channels"
  category: "Brand and positioning"
  requires: "data"
  data-needed: "Social platform data (scraper or API); G2 and Trustpilot reviews (scraper)"
  slate-tools: "get_brand_context, web_research, screenshot_page (Slate MCP); Brand Kit and Web research in the Slate app. LinkedIn and G2 data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/brand-consistency-across-channels"
  author: "Slate"
  version: "1.0.0"
---

# Brand consistency across channels

A buyer meets a brand in many places before talking to anyone: the homepage, the LinkedIn page, a G2 profile, a marketplace listing, the founder's headline. When one says "AI content platform for agencies", another "SEO tool" and a third still lists last year's plan names, the buyer, and every AI assistant reading those pages, gets a blurred picture. This skill sets the approved lines as the reference, captures what each surface actually says, separates real drift from sensible adaptation to the channel, and hands each profile owner the exact replacement text.

> **Needs live data.** LinkedIn company pages, G2 and Capterra profiles and reviews don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export or the profile text.

## When to use

- "Is our messaging consistent across channels", "audit our profiles", "update everything after the rebrand", "why do prospects call us X", "G2 still describes the old product", "our LinkedIn and website say different things".
- After a repositioning, a rename, new pricing or plans, a launch, or an agency or team change; once or twice a year as hygiene.
- Not for factual entity data (founding date, address, sameAs links, Wikidata): use `entity-consistency-audit`.
- Not for what AI engines say about the brand: use `ai-brand-narrative-audit`.
- Not for what customers and communities say: use `brand-perception-research`.
- Not for checking one draft against the voice: use `editorial-qa`.

## What you need

Required:
- **The reference**: the approved category, one-liner, core message, target audience, pillars, product and plan names, pricing model with the date, the proof points and numbers allowed in public, a voice summary and the primary CTA. From a messaging framework or the Brand Kit. If they aren't agreed, stop and run `messaging-framework` first.
- **The surfaces to check.** Default list in step 2; the user adds what's specific to them.

Ask for, or assume and state:
- **Profile text** for platforms that block reading: LinkedIn (tagline, About, specialties), G2 and Capterra (product description, categories, features, screenshots), app marketplaces, Crunchbase. Pasted text or screenshots.
- **Who owns each profile**, and when it was last edited.
- **What changed recently**, so outdated text can be traced to the change.

## Data and tools

- **In Slate:** Brand Kit holds the reference positioning, audiences, products and voice. Web research reads your site and public listings that allow it. LinkedIn, G2, Capterra and Glassdoor data are not in Slate yet: paste the text or use a scraper.
- **With the Slate MCP server:** `get_brand_context` for the reference; `web_research` with `action: "sitemap"` to list your pages, `action: "scrape"` for the homepage, About, pricing, product pages, footer and public directory listings, and `action: "google_search"` for `"<brand>"` with each platform name to find profiles the team forgot; `screenshot_page` to record how a public page looks (logo version, banner) on the audit date.
- **Without Slate:** web fetch for your own pages and open directories, the reference document pasted, platform text pasted or scraped.

## Procedure

1. **Fix the reference.** Write the approved lines in one short block. Everything is compared against it, so ambiguity here becomes noise later. In the same message, ask for the text of profiles you can't read and who owns each one.
2. **List the surfaces, by how many buyers see them.**
   - *Tier 1*, seen before first contact: homepage, pricing, About, top product pages, LinkedIn company page, the main review profiles (G2 and Capterra for B2B software; Trustpilot or Google for B2C), app store or marketplace listing, Google Business Profile for local businesses.
   - *Tier 2*: other directories and marketplaces, partner and integration listings, Crunchbase, social bios (X, Instagram, YouTube, TikTok), press kit, founder and executive LinkedIn headlines.
   - *Tier 3*: old landing pages still indexed, slide templates, email signatures, job ads.
   Record URL, owner and last-edited date for each.
3. **Capture what each surface says.** Field by field: name, headline or tagline, short description, long description, categories, audience named, claims and numbers, product and plan names, CTA, logo and banner version. Note how it was captured (fetched, scraped, pasted, screenshot) and the date. If a surface can't be read, mark it "not checked"; never reconstruct it from memory.
4. **Compare each field with the reference** and give it one class:
   - *Matches*.
   - *Fine variation*: same meaning, shortened or adapted to the channel or its audience.
   - *Drift*: the meaning is weaker, broader, generic or stresses something the brand no longer leads with.
   - *Contradiction*: category, audience, pricing or product names conflict with the reference or another surface.
   - *Outdated*: old product, plan or company names, retired claims, old logo, old numbers.
   - *Unsupported*: a claim or number with no current source.
   A difference in wording alone isn't drift.
5. **Compare the surfaces with each other.** A matrix of surface by field (category, one-liner, audience, top claim, product names). Two surfaces that each drift in a different direction matter more than one surface that's slightly off.
6. **Check the voice** on long-form surfaces (About, profile descriptions, bios): score each voice attribute 1–5. Some register change by channel is expected; a missing attribute or a voice that could belong to anyone is drift.
7. **Rank the findings.** *High*: a contradiction or unsupported claim on a tier 1 surface, or a wrong category or price anywhere. *Medium*: drift on tier 1, or a contradiction on tier 2. *Low*: wording issues and tier 3.
8. **Write the fixes.** For each finding: surface, field, current text quoted, replacement text, the character limit (check the platform's edit form; limits change), owner and effort. Adapt the reference to the field; never introduce a claim the reference doesn't hold.
9. **Leave a copy bank.** The approved text for each common field at several lengths (about 50, 150, 300 and 1,000 characters), plus the owner list and the next check date, so the next change takes an hour instead of an audit.

## Output

```markdown
## Brand consistency audit: <brand>, <date>
Reference: <source and version>. Surfaces: <n> checked, <n> not checked (why).

### Summary
<3–5 sentences: overall state, the worst contradictions, what to fix this week>

### Matrix
| Surface (tier) | Category | One-liner | Audience | Top claim | Product names | Voice | Visuals |
(each cell: matches / fine / drift / contradiction / outdated / unsupported)

### Findings
| # | Severity | Surface | Field | Current text | Class | Replacement text (limit) | Owner |

### Not checked
- <surface>: <reason>

### Copy bank
| Field | ~50 chars | ~150 chars | ~300 chars | ~1,000 chars |
```

## Quality checks

- Every finding quotes the current text and names how and when it was captured.
- Nothing on a login-walled platform was guessed; unread surfaces are listed as not checked.
- Channel adaptation wasn't reported as drift.
- Every replacement fits the field's limit and uses only claims in the reference.
- Numbers in replacements have a current source.
- Every high-severity finding has an owner.

## Common mistakes

- **Only checking the homepage.** Buyers often meet the brand first on LinkedIn, a review site or a marketplace.
- **Punishing adaptation.** A 160-character bio can't hold the whole message. Check meaning, not word-for-word sameness.
- **Guessing locked profiles.** A profile you couldn't read isn't "probably fine". Get the text.
- **New claims in the fixes.** The audit is a chance to align, not to invent a fresh tagline per channel.
- **Forgetting people.** Founder and sales team headlines often carry the old positioning longest.
- **No owner, no fix.** A findings list without owners and dates stays a list.

## Related skills

- `entity-consistency-audit`: the factual side (names, dates, addresses, sameAs links).
- `messaging-framework`: agree the reference before auditing against it.
- `brand-voice`: the voice attributes scored in step 6.
- `ai-brand-narrative-audit`: whether AI engines now repeat the aligned story.
- `directory-submissions`: get listed where you're missing, with the aligned copy.
- `brand-perception-research`: what customers and communities say back.
