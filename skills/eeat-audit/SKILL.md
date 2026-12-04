---
name: eeat-audit
description: "Audits a page and the site behind it for experience, expertise, authoritativeness and trust signals: bylines and author pages, real credentials, reviewers, sources, first-hand evidence, dates, about and contact pages, policies, disclosures and independent reputation. Every finding quotes evidence or names a source, self-published claims are kept apart from independent proof, and the fixes are split into what can be shown today, what must be collected first and what must not be claimed. Use when someone asks for an E-E-A-T audit, wants to improve trust or authority signals, add author bios or expert reviewers, review a YMYL page, or understand why sites with visible experts outrank them after a core update."
license: MIT
compatibility: "Any AI agent that can read web pages. Web search helps to check reputation outside the site. No paid data needed."
metadata:
  title: "E-E-A-T audit"
  category: "SEO: on-page and content optimisation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, screenshot_page, seo_page_audit, get_brand_context (Slate MCP); Web research, Screenshot, Page audit and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/eeat-audit"
  author: "Slate"
  version: "1.0.0"
---

# E-E-A-T audit

Reviews a page and the site around it for the signals that show readers, and search systems, who is behind the content and why it can be trusted: who wrote it and how they know, what backs each claim, what first-hand evidence it shows, and whether the business is open about who it is. Every finding cites the page or a named outside source, and nothing is invented to fill a gap: where proof doesn't exist yet, the audit says what to collect instead of suggesting a credential. In [Slate](https://slatehq.com) it also reads your Brand Kit, so it can check the page's product and pricing claims against what you've recorded.

## When to use

- "Do an E-E-A-T audit", "improve our trust signals", "should we add author bios", "do we need expert reviewers", "our competitors have doctors and lawyers on their pages", "we dropped in a core update", "is this YMYL page good enough".
- Articles, guides, reviews, comparison pages, and YMYL pages (health, money, legal, safety).
- Not for conversion trust on pricing or checkout pages (logos, security badges, guarantees): use `trust-signal-audit`.
- Not for making the brand one consistent entity across Wikidata, Crunchbase and directories: use `entity-consistency-audit`.
- Not for checking every claim in a draft: use `fact-checker`.
- Not for backlinks and authority building: use `offpage-authority`.
- Not for a full on-page SEO audit: use `onpage-seo-audit`.

## What you need

Required:
- **The page or pages**: 1–10 URLs, or one per template (article, review, product page). Or a draft, in which case only page-level signals can be scored.

Ask for, and never guess:
- **Who actually writes and reviews** the content: names, roles, relevant experience, qualifications. The audit can only recommend showing credentials that exist.
- **Proof the business holds**: case studies with permission, original data, test methods, awards or certifications (with a source for each).

Ask for, or assume and state:
- **Topic and YMYL status.** Default: classify from the page.
- **Pages that outrank you** for the main query (optional): 2–3 URLs to compare signals with.

## Data and tools

- **In Slate:** Web research reads the page, author pages, about, contact and policy pages, and searches the web for independent mentions of the brand and authors. Screenshot shows where the byline, dates and disclosures actually appear. Page audit reports structured data (Article, Person, Organization). Brand Kit holds the company profile, products and pricing to check claims against.
- **With the Slate MCP server:** `web_research` with `action: "scrape"` for the page and the site's about, contact, author and policy pages (it returns main content, so bylines in sidebars or footers may be missing: confirm with a screenshot or the HTML before reporting them absent); `screenshot_page` with `screenshot_type: "aboveTheFold"` or `"fullPage"`; `seo_page_audit` for structured data; `web_research` with `action: "google_search"` for queries like `"<author name>" <topic>` and `"<brand>" reviews -site:<domain>` to find independent mentions; `get_brand_context` for the proof points the brand claims.
- **Without Slate:** the agent's web fetch and search; view the page source for JSON-LD; Google's Rich Results Test for structured data. Nothing here needs paid data.

## Procedure

1. **Set the scope and the bar.** Name the page, its topic and its purpose. Classify YMYL: could bad information here hurt someone's health, money, safety or rights? YMYL pages need strong expertise and trust; a recipe blog doesn't need a credentialed author, a tax guide does.
2. **Inventory page signals** (checklist in `references/eeat-signal-checklist.md`): byline and author page, credentials relevant to this topic, reviewer, published and updated dates (and whether "updated" reflects real changes), sources cited (primary or secondhand), first-hand evidence (own screenshots, test details, original data, named customer examples), disclosures (affiliate, sponsored, substantial AI assistance), a headline the body supports, errors.
3. **Inventory site signals**: an about page that says who runs the business and what it does, real contact details, editorial or review policy where the site publishes advice, corrections process for publishers, privacy and terms, HTTPS, Organization and Person structured data that matches the visible pages.
4. **Check reputation outside the site.** Search for the brand and each author off-site: independent reviews, press coverage, talks, publications, professional profiles. Self-published claims ("industry-leading", "trusted by thousands") are not reputation.
5. **Build the evidence ledger.** One row per signal: what it is, where it is, and its source type: on the page, self-published elsewhere on the site, independent, or missing. Never move a self-published claim into the independent column.
6. **Rate each pillar** Strong, Adequate, Weak or Missing, quoting the evidence:
   - **Experience**: has the author or business actually done or used the thing?
   - **Expertise**: does the author have the knowledge the topic needs, and does the content show it?
   - **Authoritativeness**: do independent sources treat the site or author as a go-to source on this topic?
   - **Trust**: is the page accurate, sourced, honest about who is behind it and why it exists? Trust weighs most; the others support it.
7. **Compare with pages that outrank you** (optional): which signals do they show that you don't? Only count signals you could honestly match.
8. **Write the fixes in three groups.**
   - **Show what exists**: add bylines and author pages, name the reviewer, cite sources, show test methods and original screenshots, fix dates, complete the about page. Fastest and safest.
   - **Collect what's missing**: an expert review process, customer stories with permission, original data, author bios from the real people.
   - **Do not claim**: every credential, award, client or result without a source.
9. **Draft the assets** where facts exist: author bio (with `<placeholder>` for anything unconfirmed), a "how we tested" or "how we researched this" box, a reviewer line, and the Person and Organization properties to add (pass the JSON-LD to `schema-markup-generator`).

## Output

```markdown
## E-E-A-T audit: <URL>, <date>
Topic: <topic> | YMYL: yes / no (<why>) | Compared with: <URLs or "none">

### Summary
<2–3 sentences: overall trust picture, weakest pillar, first fix.>

| Pillar | Rating | Key evidence (quoted or linked) |
|---|---|---|
| Experience | Strong / Adequate / Weak / Missing | |
| Expertise | | |
| Authoritativeness | | |
| Trust | | |

### Evidence ledger
| Signal | Where | Source type (page / self-published / independent / missing) | Note |

### Fixes
**Show what exists** (this week)
1. <fix>: <where on the page>, <what text or element>
**Collect first**
1. <evidence to gather>: <from whom>
**Do not claim**
- <claim>: no source found

### Drafts
Author bio: <draft with placeholders>
Reviewer line: <draft>
Structured data to add: <types and properties>
```

## Quality checks

- Every rating quotes evidence from the page or links an outside source.
- No credential, award, client, statistic or result appears in a draft without a source; unknowns are placeholders.
- Self-published claims are labelled as such and never counted as independent reputation.
- Sidebar and footer bylines were checked visually or in the HTML before being reported missing.
- The YMYL classification is stated with a reason, and the bar was set accordingly.
- The framing is honest: E-E-A-T is a quality framework from Google's rater guidelines, not a score Google computes.

## Common mistakes

- **Inventing authority.** Suggesting "add your awards and enterprise clients" when none are documented creates false claims. Collect proof first.
- **Treating E-E-A-T as a checklist score.** Signals help readers and systems judge quality; a byline on thin content changes little.
- **Generic bios.** "John is a passionate marketer" shows nothing. Name the relevant experience for this topic.
- **Fake freshness.** Updating the date without changing the content breaks trust when readers notice.
- **Ignoring the site level.** A strong article on a site with no about page, no contact details and no owner still reads as anonymous.
- **Same bar everywhere.** A YMYL page with no qualified author or reviewer is a serious gap; a product changelog without a byline is not.

## Related skills

- `onpage-seo-audit`: the rest of the page's on-page signals.
- `schema-markup-generator`: write the Person, Organization and Article JSON-LD.
- `entity-consistency-audit`: make the brand consistent across the web.
- `fact-checker`: verify each claim in a draft against sources.
- `trust-signal-audit`: conversion trust on pricing and sign-up pages.
- `case-study-writer`: turn customer results into first-hand proof.
- `traffic-drop-diagnosis`: confirm a core update is the cause before a trust overhaul.
