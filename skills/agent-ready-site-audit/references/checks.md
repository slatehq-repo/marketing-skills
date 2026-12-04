# Agent readiness checks

Each check: how to test it, what passes, and its priority. Run tests with a plain HTTP client (`curl`) where shown: a scraper or browser runs JavaScript and hides problems that agents without a browser hit. Replace `example.com` with the site.

## Layer 1: Access (P0)

| Check | How to test | Pass |
|---|---|---|
| robots.txt reachable on every public hostname | `curl -sI https://example.com/robots.txt` | 200, `text/plain`, not a challenge page |
| Deliberate rules per AI role | Read the groups for search, user-triggered and training bots | Search and user-triggered bots allowed on public content; training choice written down |
| No challenge or CAPTCHA on content | `curl -s -A "Mozilla/5.0 (compatible; test)" https://example.com/pricing \| head` | The page's HTML, not a challenge or "verify you are human" page. A pass here doesn't prove verified bots pass; it shows unverified agents aren't stopped at the door |
| Private paths protected by sign-in | Check account, admin and staging URLs | They need a login. robots.txt is not protection: user-triggered fetchers may ignore it |
| Real 404s | `curl -sI https://example.com/this-page-does-not-exist-123` | 404 or 410, not 200 with a soft "not found" page |

## Layer 2: Readable without JavaScript (P0)

| Check | How to test | Pass |
|---|---|---|
| Main content in server HTML | `curl -s https://example.com/pricing` and search the HTML for a sentence and a price you can see in the browser | Text, prices and headings present in the raw HTML |
| Navigation links in HTML | Look for `<a href=` to key pages in the raw HTML | Real links, not click handlers on `div`s |
| One H1, logical headings | Raw HTML or Page audit | One H1; H2 before H3 |

## Layer 3: Guidance files (P1)

| Check | How to test | Pass |
|---|---|---|
| `/llms.txt` | `curl -sI` then read it | 200, text content type, H1 + summary + link lists; facts match the site |
| Links in llms.txt resolve | Request each link without cookies | All 200, canonical, no redirect chains; sign-in endpoints written as text |
| Docs-level llms.txt (if docs exist) | `/docs/llms.txt` or the docs platform's path | Present and linked from the root file |

## Layer 4: Markdown copies (P1 for docs and content-heavy sites, P2 otherwise)

| Check | How to test | Pass |
|---|---|---|
| `.md` URL variant | `curl -sI https://example.com/pricing.md` | 200 with Markdown, or a documented alternative |
| Content negotiation | `curl -sI -H "Accept: text/markdown" https://example.com/pricing` | Markdown returned with `Vary: Accept`, or not offered (then rely on `.md`) |
| Discoverable | HTML `<link rel="alternate" type="text/markdown" href="…">` or llms.txt says how | Agents can find the copies without guessing |

## Layer 5: Structured data (P1)

| Check | How to test | Pass |
|---|---|---|
| Organization | JSON-LD on the home page | `name`, `url`, `logo`, `sameAs` (official profiles), `contactPoint` where public |
| What is sold | Product pages | `Product` or `SoftwareApplication` with `offers` (price, currency) where prices are public |
| Valid and truthful | A schema validator; compare with visible text | No errors; every value visible on the page |

Google states that AI features in Search need no special markup; structured data still powers rich results and gives other systems unambiguous facts.

## Layer 6: Developer and agent entry points (only if the company has an API, MCP server, CLI or SDK)

| Check | How to test | Pass |
|---|---|---|
| Findable in one step | Home page footer or nav, and llms.txt | A link to API docs and the MCP setup page from the home page; URLs in llms.txt |
| OpenAPI file | The URL the docs give | Valid OpenAPI for the real API (not a template), stable URL |
| API catalog | `/.well-known/api-catalog` (RFC 9727) | Lists the API and its description, if you publish one |
| MCP discovery | Server card and a site catalog (`/.well-known/ai-catalog.json` or the newer agent-registry files), MCP registries | Server URL, transport and docs findable without reading prose. Draft standards: note the version and date checked |
| OAuth metadata | `/.well-known/oauth-protected-resource` on the **API host** | Present on the API host. Never copy it to the marketing domain: the `resource` and `issuer` values must match the host that serves them |
| Errors agents can read | Call an endpoint without a token | JSON error body and a `WWW-Authenticate` header, not plain text or HTML |

## Layer 7: Pages agents can operate (P1 for sites with forms, sign-up or checkout)

| Check | How to test | Pass |
|---|---|---|
| Accessible names | Lighthouse accessibility audit, or read the HTML | Buttons and links have text or `aria-label`; inputs have labels |
| Forms | Sign-up, demo and contact forms | Native inputs, labels, visible errors, a clear confirmation state |
| No hover-only menus or traps | Keyboard through the page | Everything reachable by keyboard |
| Stable layout | Lighthouse CLS | Cumulative Layout Shift at or under 0.1 |
| WebMCP tools (optional, draft) | Page source or browser tools | Only for transactional sites; tools call existing handlers and ask for confirmation before acting |

## Layer 8: Commerce (ecommerce only)

| Check | How to test | Pass |
|---|---|---|
| Product feed | Merchant feed URL | Complete titles, prices, availability, GTINs |
| Product markup | Product pages | `Product` with `offers`, `availability`, reviews only when real |
| Agent checkout protocols | Vendor docs | Emerging: record which ones the platform supports and the date checked |
