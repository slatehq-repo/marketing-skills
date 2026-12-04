---
name: agent-ready-site-audit
description: "Audits how usable a website is for AI agents and assistants that read it or act on it: access for agents, content readable without JavaScript, llms.txt, Markdown copies of pages, structured data, discovery of the API, MCP server and CLI, and pages an agent can operate. Delivers a pass/fail scorecard with evidence and a prioritised fix list. Use when someone asks whether AI agents can use the site, why an agent-readiness scanner scored them low, how agents find their API or MCP server, or what to fix so ChatGPT, Claude or other agents can work with their site."
license: MIT
compatibility: "Any AI agent that can fetch URLs; one that can run curl or read raw HTTP headers gives the most reliable results. Web search is optional."
metadata:
  title: "Agent-ready site audit"
  category: "AI visibility (AEO/GEO)"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, seo_page_audit, screenshot_page (Slate MCP); Web research, Page audit, Screenshot and Bot Analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/agent-ready-site-audit"
  author: "Slate"
  version: "1.0.0"
---

# Agent-ready site audit

Checks a site the way an AI agent meets it: can it get in, can it read the content without running JavaScript, does it find a short guide (llms.txt) and clean Markdown, do the structured facts match the page, can it find the API or MCP server in one step, and can it fill in a form without a human. Every check has a test, a pass rule and evidence, and the fixes come in priority order, access first. It keeps settled practice apart from draft standards, so a team doesn't rebuild its site for a proposal that may change.

## When to use

- "Can AI agents use our site?", "agent readiness audit", "why did an agent-readiness scanner give us a low score?", "how do agents find our API / MCP server?", "do we need Markdown versions of our pages?"
- Before launching an API, MCP server or CLI, or after a site rebuild.
- Not for AI bots blocked by robots.txt or the CDN, with request data: use `ai-crawler-access-audit`.
- Not for writing the llms.txt itself: use `llms-txt-builder`.
- Not for making one page quotable in AI answers: use `aeo-page-optimizer`.

## What you need

Required:
- **The domain** and its public hostnames (site, docs, help centre).

Ask for, or find and state:
- **Developer and agent surfaces**: API, OpenAPI file, MCP server, CLI, SDKs, with their URLs. If there are none, Layer 6 is "not applicable".
- **Site type**: B2B SaaS, ecommerce, publisher, local business. It decides which layers matter (forms and checkout for transactional sites, product feeds for ecommerce).
- **Key pages**: default to home, pricing, two product pages, the sign-up or demo form, and the docs home.
- **Scanner report**, if the question comes from an agent-readiness score: paste it, and the audit explains each failed check.

## Data and tools

- **In Slate:** Web research lists the sitemap and reads pages; Page audit checks one URL's headings, metadata and structured data; Screenshot shows what a page looks like. Bot Analytics (app only) shows whether AI agents and assistants actually arrive, and whether they fetch llms.txt and `.md` copies (a page's `.md` copy counts as the page).
- **With the Slate MCP server:** `web_research` with `action: "sitemap"` and `action: "scrape"` (`extract_mode: "markdown"` or `"json"`), `seo_page_audit` with `url`, `screenshot_page` with `url`. These fetch like a browser, so for the no-JavaScript and header checks use a plain HTTP request as well. Bot Analytics: not available through MCP yet; use the app.
- **Without Slate:** `curl` for status codes, headers and raw HTML; the agent's web fetch for pages; a schema validator; Lighthouse for accessibility and layout shift. Without request data you can say what an agent would get, not whether agents come.

## Procedure

1. **Set the scope.** Write down the site type, hostnames, key pages and developer surfaces. Mark layers that don't apply (no API: skip Layer 6; not ecommerce: skip Layer 8).
2. **Run the checks layer by layer.** Tests and pass rules are in `references/checks.md`. For each check record pass, fail, not applicable or not tested, with the evidence: the command or tool, the status code, the header or the HTML line.
   - Layer 1, access: robots.txt per hostname, challenge pages, private paths behind sign-in, real 404s.
   - Layer 2, no-JavaScript content: prices, headings and links in the raw HTML.
   - Layer 3, guidance: llms.txt present, accurate, links resolve.
   - Layer 4, Markdown copies: `.md` URLs or `Accept: text/markdown`, and how agents find them.
   - Layer 5, structured data: Organization, what is sold, valid and matching the visible page.
   - Layer 6, developer entry points: API docs, OpenAPI, MCP server discovery, OAuth metadata on the API host, readable errors.
   - Layer 7, operable pages: labels, accessible names, forms, keyboard access, layout shift.
   - Layer 8, commerce: feed and product markup.
3. **Walk the agent's path once, end to end.** Start at the home page as an agent with one task (for an API company: "connect to the API"; for a shop: "find the price of product X"; for SaaS: "what does the cheapest plan include?"). Count the requests and pages it takes, and note where it would stall: a page written for people with no URL, a link that 404s, a login wall, an example file that's a template. This path finding usually matters more than any single check.
4. **Label standards honestly.** For every recommendation based on a draft or proposal (llms.txt, Markdown negotiation, agent catalogs, MCP server cards, WebMCP), say "proposal" or "draft" and the date you checked. Google states its Search and AI features don't need special files or markup; don't sell these fixes as Google ranking work.
5. **Prioritise.**
   - P0: agents can't get in or can't read content (challenges, blocked user-triggered bots, JavaScript-only content, soft 404s).
   - P1: agents get in but miss the point (no or wrong llms.txt, broken links in it, no Markdown for docs, missing Organization data, API or MCP more than one step from the home page, plain-text auth errors).
   - P2: refinements (catalog files, WebMCP, `Link` headers).
   Don't recommend P2 work while a P0 fails.
6. **Write each fix so someone can ship it:** the file or page, the exact content or header, the owner (web team, docs team, backend team, CDN admin), and how to verify it.
7. **Re-test after fixes.** Re-run the failed checks and the end-to-end path. If a scanner score was the trigger, explain which checks it should move and which it can't (for example, checks it runs on a hostname you don't use).

## Output

```markdown
## Agent readiness: <domain>, <date>
Site type: <type>. Developer surfaces: <API / MCP / CLI / none>. Hostnames: <list>.

### Summary
<n> P0, <n> P1, <n> P2 failures. Biggest blocker: <one sentence>.
Agent path "<task>": <n> steps from the home page; stalls at <where>.

### Scorecard
| Layer | Check | Result | Evidence | Standard status |

### Fixes
| Priority | Fix (exact) | Owner | How to verify |

### Not tested
<checks you couldn't run and why>
```

## Quality checks

- Every result has evidence: a command, a status code, a header or an HTML line.
- No-JavaScript checks used a plain request, not a scraper or browser.
- Draft and proposed standards are labelled with the date checked.
- Layers that don't apply are marked "not applicable", not "fail".
- The end-to-end agent path was walked and its step count reported.
- No fix suggests copying OAuth metadata or other host-bound files to a different domain.

## Common mistakes

- **Chasing a scanner score.** Scanners are one vendor's checklist. Fix what stops agents; explain checks that don't apply.
- **Testing with a browser.** A page that renders fine in Chrome may be an empty shell to an agent without JavaScript.
- **Hiding the API behind marketing pages.** An MCP page with no server URL and only a "Book a demo" button is a dead end for an agent.
- **Template files left live.** A sample OpenAPI file from the docs platform is worse than none: agents trust it.
- **Treating robots.txt as security.** User-triggered agents may ignore it; protect private paths with sign-in.
- **Soft 404s.** A 200 "page not found" makes agents and scanners treat junk URLs as real pages.

## Related skills

- `llms-txt-builder`: write or fix the llms.txt this audit checks.
- `ai-crawler-access-audit`: blocks and errors from request data, bot by bot.
- `schema-markup-generator`: fix the structured data findings.
- `brand-facts-page`: one page of facts agents can quote.
- `technical-seo-audit`: crawl, render and index issues for search engines.
