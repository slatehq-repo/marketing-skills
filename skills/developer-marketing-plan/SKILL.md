---
name: developer-marketing-plan
description: "Builds a developer marketing plan: which developers to reach and where they learn, a developer funnel measured by time to first success, a trust audit of docs, pricing, free tier and signup, docs as the main acquisition channel, GitHub presence, tutorials and sample apps, community and launch channels (Hacker News, Reddit, Discord, AI assistants), the signup and first-run experience, and the hand-off from developer adoption to a sale, as a 90-day plan with owners and metrics. Use when someone asks how to market to developers, for a developer marketing or DevRel plan, docs as marketing, a GitHub strategy, how to grow an API or developer tool, or why developers sign up and don't activate."
license: MIT
compatibility: "Any AI agent. Web search and fetch help to read docs, READMEs, community threads and Hacker News's public search; analytics and keyword data make the funnel and content choices stronger but aren't required."
metadata:
  title: "Developer marketing plan"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, keyword_research, competitor_research, query_pages, get_brand_context (Slate MCP); Web research, Semrush and Ahrefs, Pages and site analytics, AI Tracker and Research in the Slate app. Hacker News data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/developer-marketing-plan"
  author: "Slate"
  version: "1.0.0"
---

# Developer marketing plan

Developers judge a product by using it: they read the docs, run the quickstart, look at the GitHub repo and ask peers or an AI assistant. A campaign can't fix a quickstart that fails, and gated docs or hidden pricing lose them before any message lands. This skill starts with a trust audit of what developers touch first, makes the docs and sample code the main acquisition channel, picks the communities where your developers actually are, fixes the path from signup to first success, and defines when a developer's usage becomes a conversation with a buyer. The result is a 90-day plan measured by activation, not stars.

## When to use

- "How do we market to developers?", "developer marketing plan", "DevRel plan", "docs as marketing", "GitHub strategy", "grow our API", "developers sign up but never make a call", "should we launch on Hacker News?".
- API products, SDKs, developer tools, infrastructure, open-source projects with a commercial product, and platforms with an integration ecosystem.
- Not for the segment, offer and sales motion as a whole: use `gtm-plan`.
- Not for writing one tutorial: use `how-to-guide-writer`.
- Not for the signup form or onboarding flow in detail: use `signup-flow-cro` and `onboarding-activation-cro`.
- Not for the Product Hunt day: use `product-hunt-launch`.

## What you need

Required:
- **The product** and how a developer starts: free tier, trial, open-source install, sandbox.
- **Who uses it**: languages, frameworks and roles of the developers who already succeed with it.

Ask for, or assume and state:
- **Funnel numbers**: docs visits, signups, first successful call or deploy, weekly active developers or projects, paid conversions. Without them, step 3 sets up the measurement first.
- **Links**: docs, main GitHub repo, pricing page, community (Discord, forum), changelog.
- **Competitors** developers compare you with, including open-source and "build it ourselves".
- **Team capacity**: who can write code samples, answer community questions, give talks.
- **The buyer**: whether developers buy on a card or hand over to an engineering manager, platform team or procurement.

## Data and tools

- **In Slate:** Web research reads docs, READMEs and results pages; Live AI search shows which tools ChatGPT, Perplexity and others recommend for developer questions. Semrush and Ahrefs give demand for developer queries ("how to <task> in <language>", error messages, "<tool> alternative") and competitors' top docs pages. Pages and site analytics give traffic and signups per docs page. AI Tracker tracks whether AI answers recommend you for those prompts over time. Research (app only) searches Reddit and YouTube.
- **With the Slate MCP server:** `web_research` with `action: "sitemap"` on the docs sitemap, `action: "scrape"` for docs pages and public READMEs, `action: "google_search"` for developer queries and `action: "llm_search"` for "best <category> for <language>". `keyword_research` with `view: "related"` and `keyword_type: "questions"` for how-to demand. `competitor_research` with `view: "organic_keywords"` on a competitor's domain, then pick out its docs pages. `query_pages` with `view: "list"` and `search: "/docs"` for traffic and key events per docs page. `get_brand_context` for positioning. Reddit and YouTube research: app only. Hacker News data isn't in Slate; read its public search (hn.algolia.com) with web fetch.
- **Without Slate:** web search and fetch, the product's analytics, GitHub's repository insights, Hacker News's public search and the communities themselves in a browser.

## Procedure

1. **Pick the developers.** One or two primary audiences by language or framework and role (backend, frontend, data, platform, mobile, ML), plus their place in buying: user, champion, evaluator or buyer. Use who already succeeds, not who you hope for.
2. **Find where they learn, with evidence.** For the top 10 tasks your product solves, check search results, AI assistant answers, Stack Overflow, subreddits, Hacker News threads, YouTube and the main Discord or Slack groups. Record which places actually discuss those tasks and which competitors show up there.
3. **Define the funnel and its numbers:** discover → evaluate (docs, README, pricing) → sign up → first success (first API call, deploy or query) → build (recurring use) → production → team or paid. Key measures: docs-to-signup rate, share of signups reaching first success within 24 hours, median minutes to first success, weekly active developers or projects, share reaching production within 30 days. Stars and downloads are secondary. Missing events become the first plan items.
4. **Run the trust audit** and mark each pass or fail with evidence: docs public and ungated; pricing and limits public; a free tier or sandbox without a card; signup without a sales call; an API key or install command on the first screen; the quickstart works copy-pasted in 10 minutes or less (run it yourself, in a clean environment); SDKs for the top languages; a status page, a changelog and security documentation; error messages that say how to fix the problem. Every fail is a plan item, ranked before any content or campaign.
5. **Make the docs the acquisition channel.** A tested quickstart per top language or framework; task guides named after the queries developers type; troubleshooting pages for the most common errors (they rank and AI answers quote them); integration guides for the tools your developers already use; a "get an API key" call to action on every page, never a gate. Give each page a clear title and description, and measure docs-to-signup per page.
6. **Set up GitHub presence.** The main README in this order: what it is in one line, why, a quickstart, example output, links to docs and community, licence. Starter or example repos per framework; issue templates and labels; a first-reply target for issues (for example, two working days); releases with notes; repository topics; a contributing guide. Measure installs and usage from the repos, not stars.
7. **Plan content developers reuse:** end-to-end tutorials with a working repo, honest comparisons with reproducible benchmarks, engineering posts on how you built or fixed something, short video walkthroughs, templates. Two solid pieces a month beats eight thin ones; every piece ships working code.
8. **Choose community and launch channels** from step 2's evidence:
   - *Hacker News:* a "Show HN" only for something people can try now; a plain title, the maker in the thread, technical answers. Never ask for votes.
   - *Reddit:* read each subreddit's rules, take part before posting, disclose that you work on the product.
   - *Discord or Slack:* run your own only if someone can answer every day; otherwise help in existing communities.
   - *Conferences and podcasts:* talk proposals 3–6 months ahead, about the problem, not the product.
   - *AI assistants:* developers ask them first; clear task docs, troubleshooting pages and an `llms.txt` file make you easier to recommend and cite.
9. **Fix signup and the first run.** Sign in with GitHub or Google, three fields at most, no phone number or card for the free tier, land on a quickstart with the user's key filled in, sample data or a sample project, a tracked first-success event, and onboarding emails triggered by what the developer did (or didn't do), sent from a person who can answer.
10. **Define the hand-off to sales.** Signals that a developer's usage has become a buying opportunity: usage near plan limits, three or more developers from one company domain, questions about SSO, SLAs, security reviews or invoicing. Route those to a technical seller, and give the champion a kit: security documentation, an architecture diagram, pricing for their usage, answers for procurement.
11. **Write the 90-day plan.** Weeks 1–4: trust-audit fails and quickstarts. Weeks 5–8: docs guides, GitHub and the first tutorials. Weeks 9–12: community and launch channels. Each line has an owner, a metric and a target.

## Output

```markdown
## Developer marketing plan: <product>, <date>
Primary developers: <language/framework, role, buying role>. Data: <sources and dates>.

### Where they learn (evidence)
| Place | Evidence (threads, results, answers) | Competitors present | Priority |

### Funnel
| Stage | Measure | Current | Target (90 days) | Source |

### Trust audit
| Check | Pass / fail | Evidence | Fix | Owner |

### Docs, GitHub and content
| Item | Type | Query or task it serves | Owner | Due |

### Community and launch channels
| Channel | Plan | Rules to respect | Owner | Metric |

### Signup and first run
<changes, events to track>

### Hand-off to sales
Signals: <…>. Route: <…>. Champion kit: <…>.

### 90-day plan
| Weeks | Actions | Owner | Metric |
```

## Quality checks

- The quickstart was run, not just read, and its time to first success is recorded.
- Every channel choice cites evidence that the developers are there.
- Funnel targets use the product's own numbers, or are marked "baseline first".
- No tactic asks for votes, stars or reviews, and every community post discloses the affiliation.
- Every content item ships with working code and serves a named query or task.
- The sales hand-off names concrete signals, not "engaged developers".

## Common mistakes

- **Campaigns before the quickstart works.** Traffic to a broken first run burns the audience. Fix the trust audit first.
- **Counting stars.** Stars measure attention, not use. Track first success and production use.
- **Gating docs or pricing.** Developers leave rather than fill in a form. Keep both public.
- **Marketing voice in technical places.** Superlatives on Hacker News or Reddit cost credibility. Show code and numbers.
- **Launching your own community too early.** An empty Discord signals a dead product. Join existing ones until you can staff your own.
- **Cold-pitching developers.** Help them build; let usage signals bring in sales.

## Related skills

- `gtm-plan`: the overall segment, offer and motion for a developer product.
- `how-to-guide-writer`: the tutorials and task guides in the docs plan.
- `signup-flow-cro`: the signup form and first screen in detail.
- `onboarding-activation-cro`: the path from signup to first success.
- `community-engagement-plan`: running community participation week to week.
- `llms-txt-builder`: the `llms.txt` file for AI assistants.
- `product-hunt-launch`: a Product Hunt day for the developer tool.
