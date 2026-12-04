---
name: entity-consistency-audit
description: "Makes a brand one clear, consistent entity across the web: sets the canonical facts, then checks the website's Organization schema and sameAs links, Wikidata, Wikipedia, LinkedIn, Crunchbase, review and category platforms, directories and social profiles for wrong, missing or conflicting names, descriptions, founding facts, locations and links, and writes each fix with the exact value and where to change it. Use when AI assistants confuse the brand with another company, repeat outdated facts, after a rebrand, move or acquisition, or when someone asks for entity SEO, knowledge panel or sameAs work."
license: MIT
compatibility: "Any AI agent with web fetch and web search. Some platforms (LinkedIn, Crunchbase, review sites) block or forbid automated reading: the user pastes or screenshots those profiles."
metadata:
  title: "Entity consistency audit"
  category: "AI visibility (AEO/GEO)"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, seo_page_audit (Slate MCP); Brand Kit, Web research, Live AI search and Page audit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/entity-consistency-audit"
  author: "Slate"
  version: "1.0.0"
---

# Entity consistency audit

AI assistants and search engines build their picture of a company from many profiles at once. When the website says "founded 2019, London", Crunchbase says 2017, LinkedIn lists an old tagline and Wikidata has no official website, the engines blend them or pick the wrong one. This skill fixes the record: it agrees the canonical facts first, checks every profile that matters for the business type against them, and writes each correction as the exact value, the field, and how to change it there, starting with the profiles AI engines already cite. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "ChatGPT confuses us with another company", "AI says we were founded in the wrong year", "clean up our brand profiles", "entity SEO", "add sameAs links", "get a knowledge panel", "update everything after the rebrand".
- After a rebrand, a name change, an office move, an acquisition or a new product line.
- Not for checking every fact AI engines state about the brand (pricing, features): use `ai-answer-accuracy-audit`.
- Not for writing the facts page itself: use `brand-facts-page`.
- Not for getting listed on new directories: use `directory-submissions`.
- Not for consistency of messaging and voice across channels: use `brand-consistency-across-channels`.

## What you need

Required:
- **The brand name** and **website**.
- **Canonical facts**, confirmed by someone who knows: legal name, brand name and any spellings to avoid, one-line description with the category word, founding year, founders, headquarters city and country, logo URL, parent company if any. Never guess a founding year or address; ask.

Ask for, or find and state:
- **Business type**: B2B software, local business, ecommerce, consumer app, agency. It decides which profiles to check (`references/profiles.md`).
- **Official profiles** the company controls, with URLs. Search for the rest.
- **Former names**, old domains, merged companies: entities to tie together or keep apart.
- **Name collisions**: other companies, products or common words with the same name.

## Data and tools

- **In Slate:** Brand Kit holds the canonical profile, products and competitors; Web research reads your site, Wikidata and public profiles; Live AI search shows how ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini describe the brand and which sources they cite; Page audit reads a page's structured data.
- **With the Slate MCP server:** `get_brand_context` for the canonical facts; `web_research` with `action: "scrape"` for pages and public profiles, `action: "google_search"` to find profiles (`"<brand>" crunchbase`), and `action: "llm_search"` with `query` and `platforms` to ask the engines about the brand; `seo_page_audit` for the home page's JSON-LD.
- **Without Slate:** the agent's web fetch and web search, and asking each assistant directly. LinkedIn, Crunchbase and review platforms block or forbid automated reading in any setup: ask the user for screenshots or the text, or mark the profile "not checked".

## Procedure

1. **Agree the canonical facts.** Fill the facts table from the Brand Kit, the About page and the user. Mark each fact "confirmed" or "assumed". Write the one-line description once and reuse it everywhere: same category word, same audience.
2. **Ask the engines who you are.** Ask three questions on each AI engine: "What is <brand>?", "Who founded <brand> and when?", "Where is <brand> based?". Add the category to the brand name if the name is a common word ("Slate, the AI marketing platform"). Record wrong or blended facts and the sources each answer cites. These sources jump to the top of the fix list.
3. **Check your own site first.** Home page, About, footer, contact page and the Organization JSON-LD: `name`, `alternateName`, `url`, `logo`, `sameAs`, `foundingDate`, `founder`, `address`. `sameAs` should list every official profile and the Wikidata item, and nothing you don't control.
4. **Check Wikidata and Wikipedia.** Search for the brand and any namesakes. Is there an item? Does it have an English description that tells it apart from namesakes, the official website, inception, founders, headquarters and profile IDs, each with a reference? Note items that wrongly merge you with another entity. On Wikipedia only record errors; fixes go through the talk page.
5. **Check the profiles for the business type**, using the list and rules in `references/profiles.md`. For each: status (complete, inconsistent, missing, unclaimed, not checked) and every field that differs from the canonical facts, quoting the current value.
6. **Find duplicates and ghosts.** Old company names, second LinkedIn pages, duplicate local listings, abandoned social accounts, profiles still pointing to an old domain. Each needs merging, redirecting or a clear "formerly" line.
7. **Write the fix list.** One row per change: profile, field, current value, correct value, how to change it (admin edit, claim the profile, suggest-an-edit form, Wikidata edit with source), owner. Order: profiles an engine cited for a wrong fact, your site and JSON-LD, Wikidata, LinkedIn and Crunchbase, then the rest.
8. **Write the JSON-LD.** A corrected Organization block with the full `sameAs` list, ready to paste.
9. **Plan the re-check.** Engines pick up profile changes slowly. Re-ask the step 2 questions after 4–8 weeks and compare.

## Output

```markdown
## Entity consistency: <brand>, <date>

### Canonical facts
| Fact | Value | Confirmed by |

### What AI engines say now
| Engine | Wrong or blended fact | Source cited |

### Profile matrix
| Profile | URL | Status | Name | Description | Founded | HQ | Website | Logo |
(each cell: "match", the differing current value, "missing" or "not checked")

### Fix list
| # | Profile | Field | Now | Change to | How | Owner |

### Organization JSON-LD
<script type="application/ld+json"> … </script>

### Re-check
<date>: repeat the engine questions in step 2.
```

## Quality checks

- Every canonical fact is confirmed by a person or a primary source; assumed facts are marked.
- Each mismatch quotes the current value and the profile URL.
- Profiles the agent couldn't read are "not checked", never guessed.
- No fix adds an unsourced Wikidata statement or asks anyone to write their own Wikipedia article.
- `sameAs` lists only profiles the company controls, plus Wikidata.
- Local businesses: name, address and phone are character-for-character identical everywhere.

## Common mistakes

- **Starting with directories.** Fix your own site and structured data first; everyone else copies from somewhere, often from you.
- **Different descriptions everywhere.** Ten slightly different one-liners give engines ten categories. Use one.
- **Ignoring namesakes.** If another company shares the name, every profile needs the category word and a description that separates you.
- **Keyword-stuffing names.** "Acme | Best CRM Software" on a business listing breaks platform rules and the entity match.
- **Editing Wikipedia about yourself.** It gets reverted and damages trust. Use the talk page and disclose.
- **Expecting instant results.** Knowledge graphs and AI answers refresh on their own schedule; measure after weeks, not days.

## Related skills

- `ai-answer-accuracy-audit`: every fact AI engines get wrong, beyond the company basics.
- `brand-facts-page`: the canonical page profiles and engines can point to.
- `schema-markup-generator`: structured data beyond Organization.
- `directory-submissions`: get listed where the business type needs to be.
- `brand-consistency-across-channels`: messaging and voice, not just facts.
