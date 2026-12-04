---
name: ad-claims-compliance-check
description: "Checks ads before launch (copy, on-image text, video scripts and the landing page behind them) against Meta, Google and LinkedIn ad policies and advertising law basics (FTC in the US, ASA and CAP in the UK): evidence for every objective claim, superlatives and comparisons, special ad categories, personal attributes such as 'Are you struggling with…', before-and-after images, testimonials and endorsements, prices, 'free' and offer terms. Every line gets pass, fix with a compliant rewrite, flag or block, with the rule it meets or breaks. Not legal advice. Use when someone asks to check ads for compliance, whether an ad will be approved, why an ad was disapproved, to review ad claims, whether a testimonial can be used, or for a pre-launch policy check."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read the landing page and each platform's current policy pages. Not legal advice: regulated categories need a qualified reviewer."
metadata:
  title: "Ad claims compliance check"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, screenshot_page, get_brand_context (Slate MCP); Web research, Screenshot and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/ad-claims-compliance-check"
  author: "Slate"
  version: "1.0.0"
---

# Ad claims compliance check

Reviews ads before they launch the way a platform reviewer and a regulator would. Every claim in the copy, on the image, in the video script and on the landing page is listed, classed and matched to the evidence behind it, then checked against the platform policies that apply (Meta, Google, LinkedIn) and the basics of advertising law (the FTC in the US, the ASA and CAP Code in the UK). Each line comes back as pass, fix with a compliant rewrite, flag for evidence, authorisation or legal review, or block. A generic review says "avoid exaggeration"; this one names the claim, the rule and the wording that can run. It is a pre-launch check, not legal advice: regulated categories still need a qualified reviewer.

## When to use

- "Check these ads for compliance", "will Meta approve this?", "why was our ad disapproved?", "review our ad claims", "can we say we're number one?", "is this testimonial OK to use?", "pre-launch policy check".
- Before launching new copy, creative or landing pages; after a disapproval; when entering a new market or a regulated category.
- Not for checking facts in articles and reports: use `fact-checker`.
- Not for whether each ad's promise matches its page: use `ad-landing-message-match`.
- Not for writing the ads: use `meta-ads-creative-concepts`, `responsive-search-ads` or `linkedin-ads-plan`.
- Not for disclosure in organic creator posts: use `creator-brief`.

## What you need

Required:
- **The ads**: every piece of text (headlines, descriptions, primary text, on-image text, voice-over, captions, end cards) and each image or video, or a description of it.
- **Platforms and placements**, and **markets** (country and language): the rules differ by both.
- **The landing page** URL for each ad.

Ask for, or assume and state:
- **Product category.** Health, finance, credit, employment, housing, alcohol, gambling, weight loss, cosmetics, supplements, crypto, politics and children's products raise the bar.
- **Evidence on file** for each claim: studies, internal data with method and date, review sources, customer permissions, awards.
- **Audience**: consumers or businesses; any chance of under-18s seeing it.
- **Past disapprovals** and the reason the platform gave.

## Data and tools

- **In Slate:** Web research reads each landing page and the platforms' current policy pages, so the check runs on today's rules. Screenshot keeps a dated capture of each landing page as a record of what was shown. Brand Kit holds product facts and the claims the brand already approved. Slate doesn't submit ads for platform review; the platform's own review stays the final word.
- **With the Slate MCP server:** `web_research` with `action: "scrape"` for landing pages and for policy pages (Meta Advertising Standards, Google Ads policies, LinkedIn Advertising Policies); `screenshot_page` with `screenshot_type: "fullPage"`; `get_brand_context` for product facts and approved claims.
- **Without Slate:** the agent's web fetch for landing pages and policy pages; the user's evidence files.

## Procedure

1. **Classify the job**: platforms and placements, markets, product category, audience. Then route the category: a Meta special ad category (housing, employment, financial products and services, social issues, elections or politics) must be declared and limits targeting; restricted categories need authorisation or certification (gambling, some financial products, healthcare and medicines, political ads); some products are banned on some platforms (LinkedIn doesn't accept political ads). Flag authorisations; block bans.
2. **List every claim**, line by line, including on-image text, voice-over, captions, end cards, and the landing page's first screen and offer terms. One row per claim.
3. **Class each claim**: objective (measurable: "cuts reporting time in half"); comparative ("faster than <competitor>"); superlative ("number one", "best", "fastest"); establishment ("clinically proven", "studies show"); testimonial or endorsement; price or offer ("free", "50% off", "from $9"); environmental ("carbon neutral", "eco-friendly"); health, money or income outcome; or puffery (opinion nobody could measure: "delightfully simple").
4. **Match evidence to each claim** before launch. The evidence must cover exactly what the claim says: the same population, measure, time frame and conditions. "Customers save five hours a week" needs a dated measurement or representative survey of customers with its method; one customer's story supports only that customer's story. Establishment claims need the level of proof they name. Comparisons need a like-for-like, current, checkable test. Puffery needs no evidence but must stay unmeasurable. When evidence is missing or narrower than the claim, rewrite the claim down to what the evidence supports.
5. **Check each line against platform policy** with `references/policy-checklist.md`: personal attributes, before-and-after and body image, misleading design, restricted content, editorial rules, trademarks and landing page requirements.
6. **Check endorsements and reviews**: real people with real experience, current; any payment, free product, employment or affiliate link disclosed; results most buyers won't get either removed or shown next to typical results; no fake, bought or AI-written reviews; written permission for every name, photo and quote.
7. **Check offers and prices**: "free" is free, with any condition stated next to it; prices show the billing period and, for consumers where required, tax; a discount's reference price is real (in the EU, the lowest price in the 30 days before the reduction); time limits have a true end date; subscription renewal and cancellation terms are clear before signup.
8. **Check the landing page** says the same thing and carries the same disclosures. An ad can't promise what the page qualifies away.
9. **Give a verdict per line**: Pass; Fix (with the rewrite); Flag (needs evidence, authorisation or legal review: say which); Block (prohibited). A rule you couldn't check is "not checked", never a pass. A disclaimer never rescues a false claim: fix the claim.

## Output

```markdown
## Ad claims and policy check: <campaign>, <platforms>, <markets>, <date>
Not legal advice. Policy pages read: <page, date>.

**Verdict:** <n> pass, <n> fix, <n> flag, <n> block. Launch: <yes / after fixes / no>.

| # | Where (ad, element) | Text | Claim type | Evidence | Rule | Verdict | Compliant rewrite |

**Category settings:** <special ad category to declare; authorisation or certification needed>
**Disclosures to add:** <where; exact wording>
**Evidence to file before launch:** <claim; what is needed>
**Not checked:** <rule; why>
```

## Quality checks

- Every line of copy, on-image text and voice-over was listed, not sampled.
- Each verdict names its rule, and the policy pages were read on the check date.
- Every objective claim has evidence that matches its scope, or a rewrite.
- Nothing passes on a rule that wasn't checked.
- Rewrites keep the selling point wherever honest evidence allows it.
- The report says it isn't legal advice and routes regulated categories to a qualified reviewer.

## Common mistakes

- **Fixing with disclaimers.** Small print can't contradict the headline; the overall impression is what counts.
- **"Are you struggling with…?"** Questions that imply the viewer's health, money, age or identity break Meta's personal attributes rule. Describe the situation or the audience instead.
- **Evidence narrower than the claim.** A survey of ten fans doesn't support "customers save hours every week".
- **Unsupported "best" and "number one".** Name the source, the measure and the date, or drop the superlative.
- **Atypical testimonials.** A star customer's result presented as normal misleads.
- **Checking the ad but not the page.** Reviewers and regulators read both.
- **Trusting last year's policy.** Rules change; read the current pages.

## Related skills

- `fact-checker`: check facts and sources in long-form content.
- `ad-landing-message-match`: whether each ad's promise matches its page.
- `meta-ads-creative-concepts`: concepts written with proof and policy in mind from the start.
- `ugc-video-ad-scripts`: creator scripts with endorsements and disclosure built in.
- `responsive-search-ads`: rewrite search ads that failed the check.
- `alternatives-page-builder`: comparison pages that name competitors fairly.
