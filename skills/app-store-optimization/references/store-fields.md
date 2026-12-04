# Store fields, limits and rules

Limits below are the ones both stores have used for years. Check App Store Connect and Play Console when you edit; if a limit there differs, the console wins.

## App Store (iOS, iPadOS)

| Field | Limit | Indexed for search | How to use it |
|---|---|---|---|
| App name | 30 characters | Yes, strongest | Brand plus the most important term: "Brand: Habit Tracker". Readable, not a list. |
| Subtitle | 30 characters | Yes | Second term plus the benefit. Don't repeat words from the name. |
| Keyword field | 100 characters | Yes | Single words, comma-separated, no spaces. No words already in the name or subtitle, no "app", no category name, no competitors' names. Singular forms usually cover plurals. |
| Promotional text | 170 characters | No | Timely message above the description; can change without a new version. |
| Description | 4,000 characters | No | Conversion only. The first lines show before "more": lead with the main benefit. |
| What's New | 4,000 characters | No | Release notes in the user's words. |
| Screenshots | Up to 10 per device size | No (captions may be read from images over time; don't rely on it) | First three decide most downloads from search. |
| App previews | Up to 3 per device size, 15–30 seconds | No | Autoplay without sound in search: show the core action at once, add captions. |
| Developer name, in-app purchase names | | Can appear in search | Name in-app purchases in plain, relevant words. |
| In-App Events | Event cards with short name and descriptions | Can appear in search and browse | Time-limited events, challenges, new seasons. |
| Custom product pages | A set number per app | For ads and links; check whether they can show for assigned keywords | One page per audience or campaign, with matching screenshots. |

Rules (App Review Guidelines on metadata):
- Metadata must describe the app accurately; no other apps' names, trademarks or irrelevant terms in the name, subtitle or keywords.
- No prices in the name, subtitle, screenshots or previews.
- Name, subtitle, keyword field and screenshots change only with a new app version submission; promotional text changes any time.

Localisations: each storefront reads its own localisation, and some storefronts also read an additional one (for example, the US store also reads the Spanish (Mexico) localisation). That adds keyword space; check Apple's current list before relying on it, and only add words that fit the second language's audience.

Tests: product page optimization tests the icon, screenshots and preview videos against the original, with up to three treatments, for up to 90 days. The name and subtitle can't be tested this way.

## Google Play

| Field | Limit | Indexed for search | How to use it |
|---|---|---|---|
| App name | 30 characters | Yes, strongest | Brand plus the main term. |
| Short description | 80 characters | Yes | The main benefit with a core term; shown on the listing. |
| Full description | 4,000 characters | Yes | Clear structure, the core terms used naturally a few times; never a keyword list. |
| App icon | 512 × 512 px | No | Distinct against competitors at small size. |
| Feature graphic | 1024 × 500 px | No | Shown in some placements and above the promo video. |
| Screenshots | 2–8 per device type | No | First three in landscape or portrait carry the decision. |
| Promo video | YouTube link | No | Core action in the first seconds. |
| Custom store listings | By country, by audience or for campaigns | | Different screenshots and copy per market or campaign. |

Rules (metadata policy):
- No performance or ranking claims ("best", "#1", "top"), price or promotion claims ("free", "sale") or emoji or repeated special characters in the app name, icon or developer name.
- No unattributed user testimonials in the description; no irrelevant or excessive keywords.
- Changes go live after review; there's no version submission needed for listing text.

Tests: store listing experiments test the icon, feature graphic, screenshots, video and descriptions against the current listing, per language, and show a confidence range. Run one variable per experiment.

## Ratings and reviews (both stores)

- Use the stores' own prompts: iOS limits its prompt to three displays per user in 365 days; Google Play's in-app review flow has a quota and may not show every time.
- Prompt after a success moment (a completed task, a streak, a saved result), never at launch or after an error.
- Both stores let developers reply publicly; a reply can prompt the reviewer to update the rating.
- Never offer rewards for reviews or ratings. Apple requires its own rating prompt instead of custom ones; and on either store, a "Are you enjoying the app?" screen that sends only happy users to the store skews ratings and invites policy trouble.

## Measuring

| What | App Store Connect | Play Console |
|---|---|---|
| Visibility | Impressions by source type (App Store search, browse, web referrer, app referrer) | Store listing visitors by traffic source (search, explore, external) |
| Conversion | Product page views to first-time downloads | Store listing visitors to acquisitions |
| Keywords | Not shown; use the ASO tool's ranks | Search terms report shows top terms that bring visitors |

Judge keyword changes after 2–4 weeks; judge conversion changes through the stores' tests, not before-and-after comparisons alone.
