---
name: free-tool-strategy
description: "Picks and plans one free tool (calculator, grader, checker, generator, template builder) that earns search traffic, links and signups: candidate tools drawn from what buyers work out right before they buy, search demand and competing tools checked per idea, a weighted scorecard, the scope of a first version, the path from the tool's result to the product, gating, the tool page, launch and measurement. Use when someone asks for free tool ideas, engineering as marketing, whether a calculator or grader is worth building, which free tool to build, or why a free tool gets traffic but no signups. Needs search demand data (volume, difficulty, who ranks): built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume, difficulty and ranking data to size demand for each tool idea. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. Web search alone gives a directional shortlist, labelled as unverified demand."
metadata:
  title: "Free tool strategy"
  category: "Growth and pricing"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "keyword_research, competitor_research, web_research, get_brand_context (Slate MCP); Semrush, Ahrefs, Web research, Live AI search, Brand Kit and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/free-tool-strategy"
  author: "Slate"
  version: "1.0.0"
---

# Free tool strategy

Chooses one free tool worth building and plans it to the point an engineer or no-code builder can start. Ideas come from what buyers calculate, check or produce right before they need the product, then each idea is tested against real search demand, the tools that already rank, and how naturally its result leads to the product. The output is a scored shortlist, one recommended tool with a first-version scope, and the numbers to judge it by at 90 days. A free tool that attracts people who will never buy is a traffic project; this skill weights buyer fit and the path to the product above raw volume.

> **Needs live data.** Search demand for tool keywords (monthly volume, difficulty and which tools rank now) doesn't come with your AI agent. [Slate](https://slatehq.com) includes it: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server.

## When to use

- "Free tool ideas", "engineering as marketing", "should we build a calculator", "a grader like the ones competitors have", "which free tool should we build", "our free tool gets traffic but no signups", "a tool that ranks for <thing> calculator".
- When content has stopped earning links, when competitors' tools rank for searches close to your product, or when prospects keep asking for the same calculation.
- Not for a broad list of link-earning assets (studies, stats pages, templates): use `linkable-asset-ideas`.
- Not for a downloadable checklist or template that captures emails: use `lead-magnet-builder`.
- Not for a buyer-facing business case used in sales: use `roi-calculator`.
- Not for building and publishing the page on Slate CMS: use `landing-page-builder`.

## What you need

Required:
- **The product and its buyers**: what it does, who buys, the main jobs it handles.
- **Target market**: country and language for search data. Default: where most customers are; say so.
- **Build capacity**: engineering weeks or no-code only, and who will maintain the tool after launch.

Ask for, or assume and state:
- **What prospects work out before buying**: questions sales hears, spreadsheets customers share, steps in onboarding, support questions.
- **Existing ideas** and any tools competitors already offer.
- **Data and API costs** the tool would need per use (paid APIs, model calls, third-party data).
- **Goal weighting**: signups, links, or brand reach. Default: signups first, links second.

## Data and tools

- **In Slate:** Semrush and Ahrefs give volume, difficulty and CPC for tool keywords, related and question variants, the pages that rank now, and (app only) the referring domains of existing tools, which shows link potential. Web research opens competing tools to try them; Live AI search shows which tools ChatGPT, Perplexity and others recommend for the job. Brand Kit gives the product and ICP; Calls (app only) show what prospects try to work out on sales calls.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "overview"` for each tool keyword, `view: "related"` with `keyword_type: "questions"` or `"related"` for variants, and `view: "organic_results"` to see which pages rank, each with `database` set to the target country; `competitor_research` with `view: "overview"` for the traffic of sites that host existing tools; `web_research` with `action: "google_search"` and `action: "scrape"` to read competing tools, and `action: "llm_search"` for "best free <tool> for <job>". Each Semrush-backed call uses workspace credits, so batch the keywords. Backlink data isn't available through MCP: use the Slate app.
- **Without Slate:** Semrush or Ahrefs through their API or MCP server for volume, difficulty, rankings and backlinks; the agent's web search to try existing tools. Without keyword data, rank ideas only on fit and feasibility and label demand "unverified".

## Procedure

1. **List the jobs before the purchase.** Collect 10–20 things a prospect needs to calculate, check, generate or convert shortly before they'd buy. Good sources: sales questions, customer spreadsheets, onboarding steps, support tickets, and the core steps the product automates. The strongest candidates are a small, free version of what the product does: a grader whose problems the product fixes, a calculator for a number the product tracks, a generator for a first draft the product improves.
2. **Turn each job into search queries.** Typical patterns: "<thing> calculator", "<thing> checker", "<thing> grader" or "test", "<thing> generator" or "template", "<x> to <y> converter", "how much <x> do I need". Pull volume, difficulty and CPC per variant in the target country. Group the variants one tool page can serve and sum their volume.
3. **Read the results page for each head query.** If the top results are tools, the intent fits. If they're articles, a tool can still win, but expect a slower climb and plan an explanation section on the page. Open the top 3–5 tools and use them: note what's missing (accuracy, speed, sign-up walls, outdated data, no export, poor mobile use). A tool with no clear gap over the best existing one needs a different idea or a different angle.
4. **Check link and AI potential.** How many sites link to the leading existing tools, and what kind (blogs, resource pages, universities, communities)? Which tools do AI assistants name for the job? Many linking sites and weak existing tools signal a good opening.
5. **Score each idea** 1–5 on: demand (summed volume), intent match, gap over the best existing tool, closeness to the product, buyer fit of likely users, build effort (5 = least), running cost and upkeep (5 = least), and link potential. Count closeness to the product and buyer fit twice. Disqualify ideas that need data you can't legally get, or whose wrong answer could hurt someone (financial, health or legal results) without expert review.
6. **Scope the first version.** Inputs: the fewest fields that give a useful result. Output: one clear result the user can act on, save or share. Write what it won't do yet. List data sources, cost per use and abuse limits (rate limits, bot checks before paid API calls). Time-box the build; ship the useful core, then add depth if usage proves the demand.
7. **Design the path to the product.** On the result screen, name the next problem the result reveals and show how the product handles it, with a call to action in that context. Choose the gate: ungated result (best for search and links), email for extras such as the full report, saving or export (the usual default), or a hard gate only when the result is personal and clearly valuable. Never put a form in front of the result the search promised; people who wanted a free calculator leave.
8. **Plan the tool page.** One page per tool, a title matching the head query, the tool above the fold, then how it works (method, formulas, data sources and their dates), worked examples, and FAQs from the question keywords. Add shareable result links or an embed code where it makes sense: they are how tools earn links.
9. **Plan the launch.** Tell the sites that link to the existing tools what yours does better; share in the communities where the job comes up; list it in free-tool directories; email customers; add it to related blog posts and the product's empty states.
10. **Set the measures before launch.** Tool uses, completion rate, email capture rate, signups attributed to the tool (UTM or first touch), signups that activate, rankings for the query group, referring domains gained, cost per use. Agree what result at 90 days means "invest more", "iterate" or "retire".

## Output

```markdown
## Free tool plan: <product>, <country>, <date>
Data: <Semrush/Ahrefs via Slate or direct>, pulled <date>.

### Scorecard
| Idea | Head query | Summed volume | KD | Results page shows tools? | Gap over best tool | Closeness x2 | Buyer fit x2 | Effort | Upkeep | Links | Total |

### Recommended tool: <name>
- Job it does and for whom:
- Queries it targets (with volumes):
- Best existing tools and what they lack:
- First version: inputs / output / not yet:
- Data sources, cost per use, abuse limits:
- Path to product and gate:
- Page outline:
- Launch list:
- Measures and 90-day decision rule:
- Owner and upkeep:

### Parked ideas (and why)
```

## Quality checks

- Every volume, difficulty and ranking came from a named source with a pull date; nothing is estimated from memory.
- Every recommended idea was checked against the live results page and the best existing tool was actually tried.
- The recommended tool's result leads to a problem the product solves, in one step.
- The first version has a written "not yet" list and a running-cost estimate per use.
- The gate never hides the result the search promised.
- The 90-day decision rule is written before launch.

## Common mistakes

- **Choosing by volume alone.** A popular tool used by students or hobbyists brings visits, not customers.
- **Building the big version first.** Months of work before anyone has used the tool; ship the core and grow it.
- **No path from result to product.** The tool solves the whole problem, so nobody needs the product next.
- **Forgetting upkeep.** Data goes stale, APIs change and paid calls get abused; name an owner and a budget.
- **Copying the leading tool.** Ranking above an established tool needs a clear reason to exist: more accurate, faster, no sign-up, better output.
- **Measuring uses, not signups.** Track signups and activation from the tool, not just sessions.

## Related skills

- `linkable-asset-ideas`: compare a free tool with other link-earning assets.
- `lead-magnet-builder`: when a template or checklist does the job without engineering.
- `roi-calculator`: a business-case calculator for sales conversations.
- `landing-page-builder`: build and publish the tool page on Slate CMS.
- `keyword-research`: the wider keyword plan the tool sits in.
- `tracking-plan`: the events that tie tool use to signups.
