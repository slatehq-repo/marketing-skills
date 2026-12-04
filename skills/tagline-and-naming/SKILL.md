---
name: tagline-and-naming
description: "Creates names for products, features, plans or companies, and taglines, from a written naming brief: 60-100 name candidates across eight naming routes, screened for meaning in each market, ease of saying and spelling, distinctiveness and fit, then checked for clashes with existing companies and products by web search, with domain, handle and trademark-register checks listed for each finalist. Use when someone asks to name a product or feature, wants name ideas, tagline or slogan options, or asks whether a name is already taken."
license: MIT
compatibility: "Any AI agent. Web search is needed for the clash check; trademark registers and domain availability are checked separately (links and steps included)."
metadata:
  title: "Tagline and naming"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, get_brand_context (Slate MCP); Web research and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/tagline-and-naming"
  author: "Slate"
  version: "1.0.0"
---

# Tagline and naming

Finds a name or tagline the team can live with for years: one that suggests the right idea, is easy to say and spell in every market it will meet, stands apart from competitors, and isn't already someone else's. It writes a naming brief first, generates widely across different naming routes, screens hard, and runs a clash check on the shortlist by searching for each name in the category and market. The clash check catches obvious conflicts; it is not legal clearance, so each finalist comes with the trademark, domain and native-speaker checks still to do. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning, voice and existing product names.

## When to use

- "Name our new product", "what should we call this feature", "name ideas for the plan", "we need a company name", "tagline options", "slogan for the campaign", "is this name taken", "does this name work in Spanish".
- A launch, a rebrand, a feature that users can't find because of its name, or a name that keeps getting misspelled.
- Not for plan names inside a pricing page rewrite: `pricing-page-copy` handles those with the rest of the page.
- Not for the brand's voice or visual identity: use `brand-voice` or `brand-guidelines-pack`.
- Not for the positioning the name should express: settle it with `positioning-statement` first.

## What you need

Required:
- **What is being named**: company, product, feature, plan, campaign or event; and the names it will sit next to.
- **The one idea** it should suggest: the outcome, the feeling, or the difference.
- **Markets and languages** where the name will be used.

Ask for, or assume and state:
- **Audience** and the personality the name should carry (three adjectives).
- **Must-haves**: length, a word or root that must stay, domain needs, works as a verb.
- **Must-avoids**: words, sounds or meanings to avoid, competitor names, names already rejected and why.
- **For taglines**: where it appears (beside the logo, homepage, ads, packaging) and the job it does there.

## Data and tools

- **In Slate:** Web research runs Google searches for each candidate in each market and reads sites that already use a name. Brand Kit gives positioning, voice, competitors and existing product names.
- **With the Slate MCP server:** `web_research` with `action: "google_search"`, an exact-match `query` (the name in quotes plus the category) and `locale` per market; `action: "scrape"` to read a site that uses the name; `get_brand_context`.
- **Without Slate:** the agent's web search. For every finalist, also check: trademark registers (USPTO trademark search for the US, EUIPO eSearch and TMview for the EU and many national offices, WIPO Global Brand Database, the UK IPO), domain availability at a registrar, app stores, and social handles. Neither Slate nor web search queries the trademark registers or domain availability: those are separate checks, by the team or its lawyer.

## Procedure

1. **Decide what kind of name it needs.** Company and product names should be distinctive. Feature names should usually be descriptive ("Bulk export", "Scheduled reports") because users must find and understand them; give a feature a brand name only if you will market it on its own. Plan names should show order or audience.
2. **Write the naming brief** in eight lines: what it is, who it's for, the one idea, personality, sound (short and sharp, soft and warm), must-haves, must-avoids, the names it sits next to.
3. **Generate 60-100 candidates** across the eight routes below, at least 6 per route. Work the idea from different sides: what it does, the result, the feeling, a metaphor, a place or object.
4. **First screen.** Drop anything that fails one of these: the hear-once, spell-once test; an unwanted meaning or slang in a target language (search it, and mark for a native-speaker check); too close in sound or spelling to a competitor; only the category word (generic names are weak and hard to protect); hard to say in a target market.
5. **Shortlist 10-15** and score them with the rubric below.
6. **Run the clash check** on the shortlist. For each name, in each market: search the exact name with the category ("name" + software, + app, + the industry); look for companies, products and apps using it; note similar-sounding names in the same category. Rate the risk: high (same or near-identical name in the same or an adjacent category), medium (same name in an unrelated category, or a similar name in the same category), low (nothing found). "Nothing found in a web search" means low risk, not available.
7. **Present 3-5 finalists** with the idea each suggests, its score, the clash evidence with links, and the checks still to do.
8. **For taglines**, write a short brief (placement, job, length), generate 20-30 across the tagline types, score with the tagline rubric, and search each finalist as an exact phrase to catch lines already in use.

## Decision rules

**Naming routes**

| Route | What it is | Known example | Trade-off |
|---|---|---|---|
| Descriptive | Says what it does | Scheduled reports (a feature) | Clear; weak to protect; best for features |
| Suggestive | Hints at the benefit | Netflix | Clear enough, protectable |
| Metaphor | Borrows an image | Amazon | Memorable; often crowded |
| Compound | Two words joined | Mailchimp | Flexible; watch awkward joins |
| Real word, unrelated | A word with no link to the category | Apple (for computers) | Distinctive, strong to protect; needs marketing to give it meaning |
| Coined | An invented word | Kodak | Easiest to own; meaningless at first |
| Root or foreign word | From Latin, Greek or another language | Volvo (Latin for "I roll") | Rich meaning; check pronunciation and meaning |
| Verb or action | Something people do | Zoom | Good for products used daily; often taken |

Trademark law sorts names from generic (can't be protected) through descriptive, suggestive and arbitrary to invented (strongest). Prefer suggestive, arbitrary or coined for anything you'll build a brand on.

**Name rubric** (0-2 each, 10 points):

| Check | 0 | 2 |
|---|---|---|
| Distinctive | The category word, or like a competitor | Stands apart in the category |
| Fits the idea | Unrelated or misleading | Suggests the idea from the brief |
| Easy to say and spell | Two or more spellings when heard | Hear once, spell once, in every market |
| Room to grow | Tied to one feature or one market | Works if the product expands |
| Clash risk | High | Low |

**Tagline types**: promise ("Payroll that's right the first time"), category and difference, belief or point of view, attitude, invitation, plain description. **Tagline rubric** (0-2 each): says something the name doesn't; only this company could say it; easy to remember (rhythm, roughly seven words or fewer); fits the voice; true and provable.

## Examples

Made-up product and names, not clash-checked: a feature that sends clients a weekly summary of agency work.

| Candidate | Route | Score | Note |
|---|---|---|---|
| Weekly Client Summary | Descriptive | 7 | Clear and findable; right for a feature |
| Recap | Suggestive | 7 | Short; very common word in software, so clash risk is medium |
| Pulse | Metaphor | 5 | Overused in the category |
| Clientcast | Compound | 6 | Fine, but "cast" suggests audio |

Recommendation: "Weekly client summary" as the feature name, because users will search the help centre for those words.

## Output

```markdown
## Naming: <what is being named>, <date>
Brief: what | who | idea | personality | sound | must-haves | must-avoids | sits next to

### Long list (by route)
### Removed at first screen (and why)
### Shortlist
| Name | Route | Distinctive | Fits | Say/spell | Room | Clash | Total |

### Clash check
| Name | Market | What the search found (links) | Risk |

### Finalists (3-5)
- <name>: the idea it suggests, why it fits, risks, checks still to do

### Taglines
| Tagline | Type | Score | Phrase already in use? |

### Next steps
- Trademark search in <registers>, classes relevant to the product (lawyer for company and product names)
- Domains and handles: <variants to check>
- Native-speaker check in <languages>
```

## Quality checks

- The brief is written down and the finalists trace back to it.
- At least six routes are used in the long list.
- Every finalist passed the hear-once, spell-once test in each market.
- Every clash rating links to what the search found; "nothing found" is rated low, never "clear".
- The output states plainly that this is not trademark clearance and lists the checks still needed.
- No finalist is only a category word.
- Taglines were searched as exact phrases.

## Common mistakes

- **Branding every feature.** Users can't find "Spark" in a menu; they can find "Scheduled reports".
- **Waiting to love it.** Distinctive names often feel strange at first; judge against the brief, not first comfort.
- **Calling a name available after a web search.** Registers, unregistered prior use and other markets all matter.
- **Checking only English.** A name with an unfortunate meaning in a target language is cheap to catch early and expensive later.
- **Taglines that repeat the name** or could belong to any competitor ("Innovation for tomorrow").
- **Too small a long list.** Ten ideas give you the obvious ones everyone else already registered.

## Related skills

- `positioning-statement`: settle the idea the name should carry.
- `brand-voice`: the personality the name and tagline must match.
- `brand-guidelines-pack`: build the identity around the chosen name.
- `headline-generator`: campaign lines once the tagline is set.
- `launch-plan`: introduce the new name.
- `transcreation`: adapt the tagline for other markets.
