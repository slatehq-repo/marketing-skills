---
name: icp-and-personas
description: "Defines the ideal customer profile and buying personas from evidence instead of opinion: won, lost and churned deals from the CRM compared segment by segment, what buyers say on recorded calls, and any customer research, turned into fit criteria with thresholds, tiers, an anti-ICP, buying triggers and two to four personas with jobs, pains, objections and their own words. Use when someone asks who our ICP is, to define our target customer or buyer personas, which segment to focus on, why pipeline quality is poor, or to update personas that no longer match who buys. Needs CRM and call data: built into the Slate app (slatehq.com), or bring a CRM export and call transcripts."
license: MIT
compatibility: "Needs CRM deal and company records and buyer call transcripts or notes. Built into the Slate app (HubSpot sync and Calls); the Slate MCP server covers the Brand Kit and web research only. Otherwise a CRM export (CSV) and pasted transcripts."
metadata:
  title: "ICP and personas"
  category: "Brand and positioning"
  requires: "data"
  data-needed: "CRM data; call transcripts"
  slate-tools: "get_brand_context, update_brand_context, web_research, import_csv_to_sheet (Slate MCP); HubSpot sync, Calls, Brand Kit, Knowledge Base and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/icp-and-personas"
  author: "Slate"
  version: "1.0.0"
---

# ICP and personas

Most ICPs are a market description ("B2B SaaS, 50–500 employees") and most personas are a stock photo with a job title. This skill builds both from what actually happened: which kinds of customers win faster, pay more and stay, which ones look similar but stall or churn, and what the people in those deals said in their own words. The output is a profile sales can qualify against, an anti-ICP that saves them time, and personas that copywriters, ads and outbound can use, each claim tied to a count of deals or calls.

> **Needs live data.** Deal and customer records from your CRM and what buyers say on recorded calls don't come with your AI agent. [Slate](https://slatehq.com) includes them: HubSpot sync and Calls are built into the Slate app. The Brand Kit and web research parts also run through the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`), but CRM and call data are in the app only for now. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export won, lost and churned deals from your CRM as CSV and paste call transcripts or notes.

## When to use

- "Who is our ICP", "define our ideal customer", "build buyer personas", "we sell to everyone", "pipeline is full of bad-fit leads", "which segment should we focus on", "our personas are out of date".
- Before positioning or messaging work, an ABM list, ad targeting, lead scoring or a move up- or down-market.
- Not for scoring individual leads: use `lead-scoring-model`.
- Not for choosing named target accounts: use `abm-target-list`.
- Not for why specific deals were won or lost: use `win-loss-analysis`.
- Not for planning customer interviews: use `jtbd-interview-guide`; to synthesise ones already done: `interview-synthesis`.

## What you need

Required:
- **Deal data** for the last 12–24 months: closed-won, closed-lost and churned, with company, industry, employee count, region, deal size, sales cycle length, lead source, product or plan, outcome, lost reason, churn date and reason, expansion. At least 30 won deals for a pattern; fewer gives a hypothesis ICP, labelled as such.
- **Call evidence**: transcripts or notes from at least 10 won and 5 lost or churned deals, discovery calls first.

Ask for, or assume and state:
- **The business goal** for the next 12 months (grow in the core, move upmarket, launch a new product). The ICP has to serve it.
- **Other research**: interviews, surveys, reviews, support tickets, product usage by account.
- **The current ICP and personas**, to compare against.
- **B2C**: customer or order data with segments; swap company fields for customer attributes (life stage, use occasion, channel, order value).

## Data and tools

- **In Slate:** HubSpot sync gives contacts, companies, deals and pipeline; ask Cowork for won, lost and churned deals in the period with their company fields. Calls gives recorded sales and customer calls to read and quote. Sheets runs the segment comparison over the deal rows. Knowledge Base holds past research. Brand Kit holds the current ICP and audiences, and is where the result is saved.
- **With the Slate MCP server:** `get_brand_context` for the current ICP and audiences; `web_research` with `action: "scrape"` to fill missing industry or size details from a sample of customer websites; `import_csv_to_sheet` to load a CRM export into Slate Sheets for the segment comparison; after approval, `update_brand_context` with `brand.idealCustomerProfile` and `audiences` (`name`, `description`, `role`, `industry`, `painPoints`, `goals`, `objections`), sending the complete audiences list because a list you send replaces the stored one. The read previews only the first three audiences: if there are more, get the full list from the user or make the change in the Slate app. CRM and call data aren't available through MCP: paste the export and transcripts.
- **Without Slate:** a CSV export from HubSpot, Salesforce or Pipedrive, transcripts from the call recorder, and research documents pasted or attached.

## Procedure

1. **Set the question.** "Which customers should new pipeline focus on for the next 12 months?" Write down the goal and any constraint (a new product, a minimum deal size). Request the exports, transcripts and anything else missing in one message.
2. **Clean the deals.** Normalise industries, size bands (1–10, 11–50, 51–200, 201–1,000, 1,000+), regions and lead sources. Split losses into lost to a competitor, lost to no decision, and disqualified. Count missing fields; don't fill them silently.
3. **Define "best customer" with data.** Top quartile on a combination of: cycle shorter than the median, retained 12+ months, expanded, deal size above the median, low support load where known. Mark them.
4. **Compare segments.** For each attribute value, and the most promising pairs (size by industry, industry by use case), compute count, win rate, median cycle, median deal size, churn rate and share of best customers. Lift = segment win rate ÷ overall win rate. Method and table: `references/evidence-method.md`.
5. **Read the calls.** Code each call for trigger (why now), alternatives considered, people involved, pains in their words, success criteria, objections and, for losses, the real reason. Tally across calls; keep quotes with the call reference.
6. **Write the ICP.** Firmographic criteria with ranges no wider than about five times (10–50 employees, not 10–500), the situation or trigger, observable signals (tools used, roles being hired, a recent event), the buying group, and must-haves versus nice-to-haves. Tier it: tier 1 meets all must-haves and has a trigger; tier 2 meets the must-haves; everything else is not a fit.
7. **Write the anti-ICP.** Profiles that look like a fit but lose, stall or churn, with the evidence (their win and churn rates), and the questions or signals sales can use to spot them early.
8. **Build the personas.** 2–4 roles that appear in won deals (for example champion, economic buyer, daily user, technical evaluator), or the main segments in B2C. Each gets a persona card: `references/evidence-method.md`. A persona needs evidence from at least three deals or calls; otherwise mark it a hypothesis.
9. **List the signals** that find the ICP in the wild, for ads, outbound and lead scoring: job posts, tech stack, funding, a new leader, a competitor's tool in use, a regulation deadline.
10. **Review and save.** Walk sales and customer success through it, record disagreements and what evidence would settle them, then save the approved ICP and personas (Brand Kit or a shared document). Refresh twice a year or after a big change in who buys.

## Decision rules

- A segment counts as a pattern only with 10 or more deals in it; below that, report counts, not rates.
- Lift of 1.3 or more with churn at or below average: strong fit. Lift of 0.7 or less, or churn well above average: anti-ICP candidate.
- Best customers decide the ICP, not the most common customers. If they differ, say so; the goal from step 1 decides which to target.
- Personas come from calls and deal roles, not from job-title stereotypes. Leave out age, hobbies and invented names unless the data supports them (B2C sometimes does).

## Output

```markdown
## ICP and personas: <company>, <date>
Evidence: <n> won, <n> lost, <n> churned deals (<period>, <CRM>); <n> calls; other: <…>.

### ICP
| Criterion | Value | Evidence (lift, win rate, churn, n) | Must-have / nice-to-have |
Triggers: … Signals: … Buying group: …
Tiers: tier 1 = …; tier 2 = …

### Anti-ICP
| Profile | Why it looks like a fit | Evidence | How to spot it early |

### Personas
<one card per persona: see references/evidence-method.md>

### What we couldn't confirm
- <gap>: how to close it (interviews, more data)

### Changes from the previous ICP
```

## Quality checks

- Every ICP criterion shows its evidence: count, lift or win rate, and churn.
- Lost and churned deals were compared, not just won deals.
- Ranges are tight enough to exclude someone.
- Each persona has at least three sources of evidence or is marked a hypothesis; quotes are verbatim with a call or source reference.
- No personal data beyond what the deliverable needs: quote what people said, not who they are.
- The ICP fits the stated business goal, or the conflict is spelled out.

## Common mistakes

- **A market instead of a profile.** "SaaS companies" includes everyone; it guides no decision.
- **Only looking at wins.** Without losses and churn, you can't tell a fit from a common profile.
- **Revenue only.** The biggest accounts can also be the slowest to close and quickest to churn.
- **Fictional personas.** "Marketing Mary, 34, loves yoga" helps no one write a better email.
- **One buyer in a group sale.** B2B deals have a champion, a budget owner and someone who can block. Profile the group.
- **Leaving it in a slide.** An ICP sales can't qualify against, and the team's tools don't use, changes nothing.

## Related skills

- `positioning-statement`: use the best-fit customer and alternatives found here.
- `messaging-framework`: persona versions of each message.
- `lead-scoring-model`: turn the fit criteria and signals into scores.
- `abm-target-list`: pick named accounts that match tier 1.
- `win-loss-analysis`: dig into why deals in a segment are lost.
- `call-insights`: more quotes, objections and pains from recorded calls.
