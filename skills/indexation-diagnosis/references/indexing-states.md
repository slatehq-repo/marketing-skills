# Indexing states: meaning, confirmation, fix

Reason names follow Search Console's Page indexing report. Check the report's own wording if Google renames a state; the logic stays the same.

## Blocked: the site told Google not to index, or Google couldn't

| State | What it means | Confirm on the page | Fix |
|---|---|---|---|
| Excluded by 'noindex' tag | A meta robots tag or `X-Robots-Tag` header says noindex | Raw HTML head and response headers; check the rendered version too, since scripts can add it | Remove at the template or plugin setting if unintended; leave it if the page shouldn't be indexed and drop it from the sitemap |
| Blocked by robots.txt | A robots.txt rule stops crawling | Test the URL against the live robots.txt rules | Allow it if the page should be indexed. If it should leave the index, allow crawling and add noindex instead |
| Indexed, though blocked by robots.txt | Indexed from links alone, without crawling | Same as above | Allow crawling and let Google see the page, or allow crawling and noindex it |
| Not found (404) | The URL returns 404 | Status code; where links to it come from | Fine if the page is gone on purpose. Redirect if it moved; fix internal links and sitemap entries that still point to it |
| Soft 404 | Returns 200 but looks empty or like an error | Thin text, "no results", "out of stock" with nothing else, an empty category | Return 404 or 410 when it is gone; add real content when it should exist; redirect when it moved |
| Server error (5xx) | The server failed when Google fetched it | Response codes over several fetches; server logs at the crawl time | Fix capacity, timeouts or errors; check firewall or bot protection that answers crawlers with errors |
| Blocked due to unauthorized request (401) or access forbidden (403) | Login, firewall or bot protection stops Googlebot | Fetch as a normal visitor and check for bot challenges | Open public pages to crawlers; keep private pages out of the sitemap and links |
| Redirect error | Chains too long, loops, empty or bad redirect URLs | Follow every hop | One hop to a final 200 URL |
| Page with redirect | The URL redirects; the target is indexed instead | The hop and the target | Normal for moved pages. Remove these URLs from sitemaps and internal links |
| Alternate page with proper canonical tag | The page points its canonical elsewhere and Google agreed | Canonical value | Normal for variants, parameters and print versions; no action |

## Google's choice: the page is reachable, but Google decided not to index it (yet)

| State | What it usually means | What to check | Fix |
|---|---|---|---|
| Crawled, currently not indexed | Google fetched the page and judged it not worth indexing now: thin, near-duplicate, low value compared with similar pages, or weakly linked | Unique text share, overlap with sibling pages, internal links, whether the template produces many similar pages | Merge near-duplicates into one stronger page (301), add substance that similar pages lack, link it from relevant strong pages; remove pages with no purpose |
| Discovered, currently not indexed | Google knows the URL but hasn't crawled it: limited crawling for the site, too many low-value URLs competing, weak internal links, slow server | How many URLs the site exposes compared with pages worth indexing, internal links to the page, server response times, sitemap `lastmod` accuracy | Cut or block low-value URL spaces (filters, parameters, calendars), link the page from frequently crawled pages, keep sitemaps clean and `lastmod` honest, speed up responses |
| Duplicate without user-selected canonical | Google sees duplicates and none declares a canonical | Which URLs duplicate it (parameters, http and https, trailing slash, case) | Declare a self-referencing canonical on the main URL and redirect or canonicalise the variants |
| Duplicate, Google chose different canonical than user | Your canonical says A, Google chose B | Compare A and B: content, internal links, sitemap entries, hreflang, redirects | Make every signal point at A (links, sitemap, hreflang, redirects), or accept B if it really is the better version |

## Removal decisions

| Situation | Action |
|---|---|
| Page moved or has a close equivalent | 301 to the equivalent |
| Page deleted for good, no equivalent | 410 (or 404) |
| Page needed by users but not by search (thank-you, account, internal search) | noindex, keep crawlable |
| Many near-identical pages | Merge into one, 301 the rest |
| Urgent, temporary hide | Search Console's Removals tool (temporary only), then a permanent fix |

## Timelines to expect

- Removing an accidental noindex or robots block: often days for important pages, weeks for the rest.
- Canonical changes: weeks, because Google re-evaluates the duplicate cluster.
- "Crawled" or "Discovered, currently not indexed": weeks to months after the pages or the site improve; there is no instant switch.
- "Validate fix" in Search Console runs for up to a few weeks and reports progress per reason.
