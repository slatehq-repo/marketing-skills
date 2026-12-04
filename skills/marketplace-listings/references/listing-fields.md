# Listing fields, marketplace notes and pre-submission check

Load this for steps 1, 4 and 5 of `marketplace-listings`. Field names differ by marketplace; map each one to the closest row below. Limits are deliberately left blank: read them from the marketplace's current guidelines and write them into the field table.

## Field table template

| Field | Limit (from guidelines) | Draft | Characters | Rule check |
|---|---|---|---|---|
| App name | | | | |
| Tagline or subtitle | | | | |
| Short description or app card text | | | | |
| Long description | | | | |
| Feature bullets | | | | |
| Screenshots (size, count) | | | | |
| Video | | | | |
| Categories | | | | |
| Search terms or keywords | | | | |
| Pricing | | | | |
| Requirements | | | | |
| Permissions or scopes | | | | |
| Support, privacy, terms, security | | | | |

## Field by field

**App name.** Your brand, plus what it does if the marketplace allows a descriptor ("<Brand>: AI visibility reports"). Never the host's trademark as part of your name unless the guidelines explicitly allow it; "for <Host>" is allowed in some places and not others. No keyword lists.

**Tagline or subtitle.** One line, a result for the host's user in the host's words: "See which campaigns create HubSpot deals" beats "Marketing analytics platform". No superlatives.

**Short description.** What it does, for whom, and the key data it uses, in one or two sentences. This text often appears in search results and category pages, so put the search term a buyer would type in it naturally.

**Long description.** In this order, with short paragraphs or the marketplace's allowed formatting:
1. The problem, as the host's user feels it (one or two sentences).
2. What the integration does, in three to five sentences, naming host objects.
3. What syncs: a short list or table of objects, direction (one-way or two-way) and frequency (real time, hourly, daily).
4. Who it's for: roles and company types; who it isn't for.
5. How setup works: the steps from install to first result, and how long it takes.
6. Pricing: free with any plan, or which of your plans it needs; which host editions it requires.
7. Support and security: where to get help, response time, where the security and privacy documents are.

**Feature bullets.** Three to six, each starting with a verb and naming a host object or job: "Create <Host> tasks from …", "Sync … to … every hour", "Filter … by …". One capability per bullet. No bullets about your company.

**Screenshots.** Four to six, each with a caption that states the result:
1. The integration working inside the host's interface, producing the main result.
2. The setup or connection screen, to show it's quick.
3–5. One key capability each, with real-looking but invented sample data (never a real customer's data).
6. Optional: the result in your product, if the user works in both.
Keep text in screenshots readable at the marketplace's thumbnail size. Check whether prices, ratings, testimonials or device frames are allowed.

**Video.** 60–120 seconds: the problem in one sentence, install, connect, first result, one advanced capability, where to get help. Captions on. No long logo intro.

**Categories.** The primary category is where buyers browse for your job, which may not be the most obvious label; check where the listings you compete with sit. Add secondary categories only where the integration genuinely fits.

**Search terms.** Where there's a keyword field, use the words buyers type in the marketplace search, not internal names. Elsewhere, the name, tagline and short description carry the search terms.

**Pricing.** Say clearly what's free, what needs a paid plan, any trial, and whether billing happens in your product or through the marketplace.

**Requirements.** Host plan or edition, admin rights needed, whether a separate account with you is required, supported regions and languages.

**Permissions or scopes.** One line per permission: what it is and why the integration needs it. Ask only for what the integration uses; extra scopes slow reviews and scare admins.

**Support, privacy, terms, security.** Support URL and email, hours and response time, documentation, status page; privacy policy, terms, DPA; certifications you actually hold (for example a SOC 2 report or ISO 27001 certificate) and how to request documents.

## Marketplace notes

These change; confirm each in the current partner documentation.

| Marketplace type | What usually matters |
|---|---|
| CRM and business platforms (Salesforce AppExchange, HubSpot App Marketplace, Microsoft AppSource) | Security or compliance review before listing (mandatory on AppExchange for apps that access customer data); install minimums before listing or certification on some (HubSpot); edition requirements stated precisely; enterprise buyers read the security section |
| Ecommerce (Shopify App Store and similar) | App review before listing; strict content rules (no host name in the app name, no unverifiable claims); performance and design badges earned by meeting published criteria; reviews and ratings weigh heavily in ranking |
| Collaboration (Slack Marketplace, Atlassian Marketplace, Google Workspace Marketplace) | Review against published guidelines; privacy policy and support page required; OAuth verification for sensitive Google scopes; security and trust programs on Atlassian |
| Browser extensions (Chrome Web Store) | A single, clearly stated purpose; a justification for each permission; privacy practices disclosure |
| Integration platforms (Zapier, Make and similar) | The listing is the app's triggers and actions: name them in plain words and publish a few ready-made templates for common jobs |
| Cloud marketplaces (AWS, Azure, Google Cloud) | Enterprise procurement: buyers can often pay through their cloud bill and count it against committed spend; private offers for negotiated deals; the listing matters less than the sales motion around it |
| Partners' integration directories | Short copy pack in their format; a link to your integration page; refresh it when you ship something new |

## Pre-submission checklist

- [ ] Every field within the current limit; guideline URL and date recorded.
- [ ] Name has no host trademark misuse and no keyword stuffing.
- [ ] Tagline and first bullet use host vocabulary and name a result.
- [ ] No "#1", "best", "leading", competitor names or claims without proof.
- [ ] No "official", "certified" or "partner" wording without the matching badge or agreement.
- [ ] First screenshot shows the integration working inside the host.
- [ ] Screenshots follow the rules on prices, reviews and testimonials; sample data is invented.
- [ ] Data-sync table and permissions match the build.
- [ ] Pricing and requirements are unambiguous.
- [ ] Support, privacy policy, terms and security links work.
- [ ] Install URL or parameter for tracking is in place.
- [ ] Someone owns replies to reviews and the quarterly update.
