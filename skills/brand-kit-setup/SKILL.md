---
name: brand-kit-setup
description: "Fills the Slate Brand Kit from the company's own site and the team's answers: brand profile and domains, ideal customer profile, products with features, differentiators and pricing, audiences with pains, goals and objections, competitors, voice, calls to action, writing samples and markets, each field sourced and confirmed before it's saved. Use when someone sets up a new Slate workspace or client, says the Brand Kit is empty, thin or out of date, wants Slate's outputs to stop getting brand details wrong, or needs the kit updated after a rebrand, pricing change or launch. Requires Slate (slatehq.com): the Brand Kit."
license: MIT
compatibility: "Requires a Slate workspace (app or MCP server) and permission to edit its Brand Kit. Web research in Slate, or the agent's own web fetch, reads the company's site. The logo, icon and brand colours are set in the Slate app."
metadata:
  title: "Brand Kit setup"
  category: "Brand and positioning"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, update_brand_context, web_research, competitor_research (Slate MCP); Brand Kit, Web research and Knowledge Base in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-kit-setup"
  author: "Slate"
  version: "1.0.0"
---

# Brand Kit setup

Every piece of work in Slate starts from the Brand Kit: the articles, the AI visibility prompts, the competitor comparisons, the voice of each draft. A thin or wrong kit means every output repeats the same mistake. This skill reads the company's own pages and documents, drafts each field with its source, separates what the site shows from what was inferred, asks the team only what research can't answer, and saves the approved result so the whole workspace works from one set of facts.

> **Requires Slate.** This skill runs on the Brand Kit (the workspace's brand profile, ideal customer profile, products, audiences, competitors, voice and CTAs) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Set up our Brand Kit", "fill in the Brand Kit", "the Brand Kit is empty", "Slate keeps getting our pricing wrong", "add our new product", "update the competitors", "we rebranded".
- A new workspace, or an agency adding a client; after a rebrand, a pricing change, a new product line or a new market.
- Not for defining the voice from scratch: use `brand-voice`, then save it here.
- Not for working out positioning or the ICP: use `positioning-statement` or `icp-and-personas` first.
- Not for full client onboarding with tracking and baseline audits: use `client-onboarding`.
- Not for a context file outside Slate: use `product-marketing-context`.

## What you need

Required:
- **The main domain**, plus other owned domains (app, docs, regional sites).
- **Edit access** to the workspace's Brand Kit. If a save is refused for permissions, a workspace admin has to make it.

Ask for, or find and confirm:
- **Pricing**, if it isn't public, and the date it was last true.
- **Competitors** the sales team meets in deals (3–7).
- **The ideal customer** in the team's own words, and who is a poor fit.
- **The primary call to action** and its URL.
- **Voice**: an existing voice guide, or two to five pages that sound most like the brand.
- **Markets**: countries and languages.
- **Documents**: sales deck, positioning doc, one-pagers.

## Data and tools

- **In Slate:** the Brand Kit is the record this skill fills, including the logo, icon and brand colours, which are set in the app. Web research reads the company's pages. Knowledge Base holds uploaded decks and positioning documents worth reading first. Semrush and Ahrefs show a candidate competitor's authority, traffic and top keywords.
- **With the Slate MCP server:**
  - `get_brand_context` first: it returns the name, description, ICP, domains, competitors and writing style, plus counts and a short preview of products, audiences, content and geography.
  - `web_research` with `action: "sitemap"` to list the site's pages, `action: "scrape"` with `extract_mode: "json"` (products, features, proof points, pricing signals, audience) or `"markdown"` for the text, and `action: "google_search"` for "<brand> alternatives" or "<category> software" to find competitors.
  - `competitor_research` with `view: "overview"` to check that a candidate competitor's domain is real and comparable.
  - `update_brand_context` to save, with these fields: `brand` (`name`, `urls`, `description`, `idealCustomerProfile`); `competitors` (`name`, `url`, `description`); `writingStyle` (`authorPersona`, `ctaText`, `ctaDestinationUrl`); `writingSample` (`outLine`, `urls`); `products` (`name`, `description`, `keyFeatures`, `differentiators`, `idealCustomer`, `pricing`, `competitors`); `audiences` (`name`, `description`, `role`, `industry`, `painPoints`, `goals`, `objections`); `geography` (`name`, `description`, `language`); `content` (`name`, `outline`, `samples`, `ctaText`); `brandCustomVariables` (`key`, `value`) for other stable facts.
  - Write rules: inside `brand` and `writingStyle`, fields you leave out keep their values. Any list you send (competitors, products, audiences, geography, content, custom variables) replaces the stored list whole, so send the complete list. An empty competitor list is ignored and can't clear it. `brand.name` is required when no kit exists yet. The logo, icon and colours can't be set through MCP.
  - Read limits: the read shows competitors in full, but only a count and a short preview (the first three entries) of products, audiences, content, geography and custom variables, and it doesn't show the writing sample. Send one of those lists only when it's empty or the user has given you its full current content; otherwise make the change in the Slate app, where single entries can be added or edited without resending the list.
- **Without Slate:** there is no Brand Kit to fill. The same research can produce a context file instead: use `product-marketing-context`.

## Procedure

1. **Read the current kit.** Mark every field filled, empty, stale (old product names, old prices, a retired tagline) or conflicting with the site. Never overwrite a filled field without showing the old and new value side by side.
2. **Gather sources, within limits.** List the sitemap, then read 6–8 pages: home, product or features, pricing, About, one or two case studies, a solutions or industry page, and one recent post that sounds like the brand. Read uploaded decks first if they exist. Check every fetch worked: an empty page, a cookie wall or a "please enable JavaScript" shell is a failed read, not a thin brand; say so and ask for the text.
3. **Draft each field with a source and a label.** Label every line *observed* (stated on the site), *company claim* (adjectives and outcomes the site asserts), *confirmed* (the user said so) or *inferred*. Field guidance:
   - **Description**: 60–120 words: what it is, who it's for, the main outcome, the category. Plain words, no superlatives copied from the hero.
   - **Ideal customer profile**: 80–150 words: company type, size, region, the trigger that makes them buy, the roles involved, and who it's not for.
   - **Products**: one entry per product or product line, not per feature. Key features as a short list; differentiators only where there's proof; pricing exactly as published, with the date read.
   - **Audiences**: 2–4 buying roles (B2B) or customer segments (B2C), with pains, goals and objections in customers' words where you have them.
   - **Competitors**: 3–7: the ones met in deals first, then those that keep appearing in search results and AI answers. One line each on how they differ.
   - **Writing style**: the author persona is the short version of the voice (who writes, stance, three to five attributes with their limits, words to avoid). One primary CTA and its URL.
   - **Writing sample**: an outline of a typical on-voice piece and two to five URLs of the most on-voice pages.
   - **Geography**: each market with its language.
   - **Custom variables**: stable, sourced facts other work needs (founding year, certifications, integrations), as key and value.
4. **List the gaps as questions.** Private pricing, a site that disagrees with the team about the ICP, an unclear product line-up, missing competitors. Never fill a gap with a plausible guess.
5. **Ask once.** Show the drafted kit as a table (field, proposed value, source, label) and all the questions in one message.
6. **Save after approval.** Write exactly the approved values. Send complete lists. Write the core profile, writing style and lists in as few calls as the tool allows, and keep a copy of the previous values so a mistake can be put right.
7. **Read it back.** Call the read again and compare field by field; for lists, check the counts and the preview. Report anything that didn't save. Claim only what the read-back shows.
8. **Hand over.** Say what's still missing (often the logo and colours, which the user sets in the app), and when to refresh: a pricing change, a new product, a rebrand, or every quarter.

## Output

A change summary in chat (and as a document when the user wants one):

```markdown
## Brand Kit: <brand>, <date>
Sources read: <pages and documents, with dates>. Failed reads: <list or none>.

### Saved
| Field | Before | After | Source | Label |

### Not saved (needs an answer)
- <field>: <question> (recommendation: <…>)

### Set in the Slate app
- Logo, icon, brand colours: <present / missing>

### Next refresh
<trigger or date>
```

## Quality checks

- Every saved value has a source and a label; inferred values were confirmed before saving.
- No superlatives or unverified numbers copied from marketing pages into the description or differentiators.
- Prices carry the date they were read.
- Lists were sent complete; the read-back shows the same counts as before plus the additions.
- Competitors are real domains that were checked, not names from memory.
- The user approved the exact values before the save, and the reply names only fields the read-back confirms.

## Common mistakes

- **Copying the hero line.** "The world's most powerful platform" is a claim, not a description. Describe what it does and for whom.
- **One product per feature.** Twelve "products" that are really features fragment everything built on the kit.
- **Partial lists.** Sending only the new competitor replaces the whole list with one entry. Send the full list every time.
- **Guessing the gaps.** A wrong price or ICP in the kit spreads into every article, prompt and report. Leave it empty and ask.
- **Trusting a failed fetch.** A JavaScript-only page returns almost nothing; that isn't evidence the brand has nothing to say.
- **Saving before approval.** The kit is shared by the whole workspace. Show the change first.

## Related skills

- `brand-voice`: define the voice properly, then store its short version here.
- `positioning-statement`: settle the positioning before writing the description and differentiators.
- `icp-and-personas`: build the ICP and audiences from CRM and call evidence.
- `client-onboarding`: the full new-client setup this kit is part of.
- `ai-prompt-set-builder`: turn the audiences and competitors saved here into tracked AI prompts.
- `knowledge-base-curator`: keep the facts, proof and approved claims behind the kit current.
