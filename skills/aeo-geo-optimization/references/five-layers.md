# The five layers: audit checklist

Score each target page pass or fail on every check and quote the evidence (the sentence, the heading, the markup line). A page passes a layer when it passes every check marked **must** and most of the rest. Work in layer order: a failure in layer 4 (access) blocks everything above it, so check it first on any page that has never been cited.

## Layer 1: Extractable structure

AI answers are built from passages, not whole pages. A passage gets lifted when it answers one question on its own.

| Check | Pass when |
|---|---|
| **Must:** answer first | The first one or two sentences under the H1 answer the page's main question in 60 words or fewer. |
| **Must:** question-shaped headings | Most H2s are phrased the way a buyer asks ("How much does X cost?", "X vs Y: which is better for small teams?"). |
| Self-contained sections | Each H2 section makes sense read alone: no "as mentioned above", the subject is named, not "it". |
| Definitions early | A term the page is about is defined in one sentence ("X is a … that …") before it is discussed. |
| Tables for comparisons | Two or more options compared on two or more criteria sit in a table, not prose. |
| Numbered steps | Any process is a numbered list, one action per step. |
| Short summary | A 3–6 bullet summary at the top or bottom of long pages. |
| Scope stated | Long guides say what they cover and what they don't, so summaries don't blur scope. |

Before: "Pricing depends on many factors, and every team is different, so it's worth thinking about what you need before you choose a plan."
After: "Plans start at <price> per seat a month for up to <n> users; the Business plan adds SSO and audit logs at <price>. Annual billing saves <x>%."

## Layer 2: Citation-worthy evidence

Engines prefer sources that carry facts they can't get elsewhere.

| Check | Pass when |
|---|---|
| **Must:** specific numbers | At least three concrete figures (prices, counts, benchmarks, time frames), each with its source or date. |
| Original material | The page has something only you can publish: your own data, product screenshots, customer results, a tested method. |
| Named author | A real person with a one-line credential, linked to an author page. |
| Visible dates | Published and last-updated dates in the page text; updated within 6 months for fast-moving topics. |
| Sources cited | Claims about the market link to the primary source, not to a summary of it. |
| No vague modifiers | "Many", "a lot", "fast", "leading" replaced by the number or removed. |

## Layer 3: Structured data

| Check | Pass when |
|---|---|
| **Must:** right type | JSON-LD type matches the page: Article or BlogPosting for posts, Product or SoftwareApplication for product pages, FAQPage only for real FAQ blocks, HowTo for procedures, ItemList for ranked lists, Organization on the homepage. |
| Recommended properties | Not just the required fields: author, datePublished, dateModified, image, publisher, and for products offers and aggregateRating when they are shown on the page. |
| Matches the page | Every value in the markup is visible on the page. Markup that claims what the page doesn't show is a risk, not a help. |
| Organization identity | Organization markup carries name, logo, URL and sameAs links to the official profiles. |

## Layer 4: AI-readable access

| Check | Pass when |
|---|---|
| **Must:** crawlable | robots.txt doesn't block the AI search crawlers (for example OAI-SearchBot, PerplexityBot, Claude-SearchBot). Training crawlers (GPTBot, ClaudeBot, Google-Extended) are a separate business decision; record it. |
| **Must:** no edge blocks | CDN or firewall bot rules don't challenge or block those user agents. Check the CDN's bot settings, not only robots.txt. |
| **Must:** in the HTML | The main answer, prices and tables are in the server-rendered HTML, not loaded by client-side scripts or only inside images and PDFs. |
| Indexed | The page returns 200, is self-canonical, has no noindex, is in the sitemap, and appears in Google and Bing for its title. |
| llms.txt | A curated llms.txt at the root: one-sentence description, short context, 10–30 key pages with one line each. Plain text or Markdown, every link resolving without redirects. |

## Layer 5: Entity signals

| Check | Pass when |
|---|---|
| **Must:** one description | The brand's name, category and one-line description match across the homepage, About page, Organization markup and main profiles. |
| Profiles complete | LinkedIn, Crunchbase, the relevant review sites and directories exist, are current and use the same description. Wikipedia and Wikidata only where the brand meets their notability rules. |
| Cited sources cover you | The third-party pages engines cite for your priority prompts mention you. Each one that doesn't is a target for `third-party-citation-outreach`. |
| No name confusion | If another company shares the name, your pages say plainly which one you are. |

## Reading the result

- Fails in layer 4: fix first. Nothing above it matters until engines can read the page.
- Passes layers 1–4 but still not cited: compare with the cited pages for layer 2 depth, then look at layer 5. Shortlist answers ("best X for Y") lean on what third parties say.
- Every page fails layer 1: a template or house style problem. Fix the template and the writing guide, not page by page.
