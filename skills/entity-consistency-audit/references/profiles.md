# Profiles to check, and how to fix each

Pick the profiles that exist for the business type, plus any profile an AI engine cited for a wrong fact. "Fetch" means the agent may read the public page; "ask" means the site blocks or forbids automated reading: ask the user for a screenshot or the text, or mark it "not checked".

## Everyone

| Profile | Read | Fields to compare | How to fix |
|---|---|---|---|
| Own website: home, About, footer, contact | Fetch | Name, description, founding year, HQ, logo, social links | Edit in the CMS |
| Organization JSON-LD on the home page | Fetch | `name`, `alternateName`, `url`, `logo`, `sameAs`, `foundingDate`, `founder`, `address` | Edit the template; validate |
| Wikidata | Fetch | Label, description, aliases, instance of, official website (P856), inception (P571), founded by (P112), headquarters location (P159), logo, profile IDs (for example X username P2002, LinkedIn company ID P4264, Crunchbase organization ID P2088) | Edit with a Wikidata account. Every statement needs a reference to an independent, public source. Create an item only if the company meets Wikidata's notability rules (independent coverage). Disclose any paid or employee editing |
| Wikipedia | Fetch | Description, founding, founders, HQ | Never write or edit your own article. Request corrections on the article's talk page with sources, and disclose your connection |
| LinkedIn company page | Ask | Name, tagline, website, industry, size, HQ, founded | Page admin edits it |
| Crunchbase | Ask | Description, founded, founders, HQ, website, socials | Claim the profile, or submit changes through its edit form |
| X, YouTube, Instagram, Facebook, TikTok | Ask or fetch | Display name, bio, website link | Account owner edits it |

## B2B software

| Profile | Read | Notes |
|---|---|---|
| G2, Capterra, TrustRadius | Ask | Category, description, pricing, website. Vendors claim and edit their listing; categories need the vendor portal |
| Product Hunt | Fetch | Tagline, website, makers |
| Integration marketplaces (CRM, ecommerce, cloud app stores) | Fetch | Listing name, description, publisher name must match the brand |
| GitHub organisation (developer tools) | Fetch | Name, description, website, verified domain |

## Local businesses

| Profile | Read | Notes |
|---|---|---|
| Google Business Profile | Ask | Name (no keywords added), address, phone, hours, category, website |
| Bing Places, Apple Business Connect | Ask | Same fields as Google; often forgotten |
| Yelp and industry directories | Ask or fetch | Name, address and phone exactly as on the site |

## Ecommerce and consumer brands

| Profile | Read | Notes |
|---|---|---|
| Marketplace brand stores | Ask | Brand name, description, logo |
| Review platforms (for example Trustpilot) | Ask | Company name, website, category |
| App store listings | Fetch | Developer name, description, support URL |

## Data aggregators you can't edit directly

Business data providers (company databases, sales-intelligence tools) copy from the profiles above. Fix the sources first; most offer a "suggest a correction" form for what remains.

## Order of fixes

1. Your own site and JSON-LD (you control them; engines read them).
2. Any profile an AI engine cited for a wrong fact.
3. Wikidata (feeds knowledge graphs and assistants).
4. LinkedIn and Crunchbase (widely copied by data providers; check your own AI citations to see how often engines use them).
5. Category platforms and directories for the business type.
6. Everything else.
