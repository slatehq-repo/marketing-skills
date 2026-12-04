---
name: martech-stack-audit
description: "Audits the marketing tool stack: builds one inventory of every tool from finance records, the login provider and the website's own tags, with owner, cost, paid and active seats, renewal date and the job it does; maps tools to jobs to show overlap and gaps; traces how data moves between tools and where it breaks or is copied by hand; finds tags of cancelled or unknown tools still loading on the site; and recommends keep, consolidate, renegotiate or cut per tool, with savings computed from the inventory and a plan dated around renewal notice periods. Use when someone asks for a martech audit, a marketing tech stack review, which tools can we cut, we have too many tools, software spend review, tool overlap, or what's missing from our stack."
license: MIT
compatibility: "Any AI agent. Needs the tool list with costs and usage: a finance export of software spend, admin consoles or the login provider for active users, and the owner of each tool. Web fetch or the site's tag manager export helps find scripts loading on the site."
metadata:
  title: "Martech stack audit"
  category: "Marketing operations and automation"
  requires: "none"
  data-needed: "None"
  slate-tools: "create_sheet, import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, mind_grep, create_artifact (Slate MCP); Sheets, Brain and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/martech-stack-audit"
  author: "Slate"
  version: "1.0.0"
---

# Martech stack audit

Answers three questions about the marketing stack with evidence instead of opinions: what do we pay for, what do people actually use, and where does data fall between tools. It builds the inventory from three sources that each miss different tools (finance, the login provider, the website's tags), measures use from active seats rather than from who says they need a tool, and computes savings from the inventory instead of promising a percentage up front. Every recommendation is tied to a renewal date, because a cut decided a week after auto-renewal saves nothing for a year.

## When to use

- "Audit our martech stack", "which tools can we cut", "we pay for too many tools", "review software spend before budget season", "do we have two tools doing the same thing", "what's missing from our stack", "a new marketing lead wants to know what we run".
- Before annual budgeting, after a reorganisation or acquisition, when a new marketing leader starts, or when reports from two tools disagree.
- Not for the CRM's records themselves: use `crm-data-hygiene`.
- Not for which events and conversions to track: use `tracking-plan`.
- Not for how fast pages load because of scripts: use `core-web-vitals-triage` (this audit lists the tags; that skill measures their cost).
- Not for splitting media budget across channels: use `channel-mix-planner`.

## What you need

Required:
- **Software spend for the last 12 months**: a finance export of card and invoice payments to software vendors, from all budgets that pay for marketing tools (marketing, sales, web, agencies billing tools to you).
- **Owners**: one person per tool, or "unknown" (a finding in itself).

Ask for, or find and state:
- **Active users per tool**: from each tool's admin console or the login provider (single sign-on) app list, last 30 and 90 days. If unavailable, mark "not measured"; never estimate it.
- **Contracts**: renewal dates, notice periods, auto-renewal, committed seats or volumes.
- **The website's tags**: a tag manager container export, or fetches of the homepage, pricing, blog, signup and thank-you pages.
- **Goals and pains**: the quarter's goals, and what people complain about (manual exports, reports that don't match).
- **Scope**: marketing only (default), or the whole go-to-market stack including sales tools.

## Data and tools

- **In Slate:** Sheets holds the inventory, one row per tool, which owners can fill in themselves. Brain holds past decisions about tools ("we bought X for the events team in <year>"), useful for why something exists. Artifacts keep the audit report to share with finance and leadership. Slate itself is part of the stack and gets audited like any other tool.
- **With the Slate MCP server:** `import_csv_to_sheet` turns the finance export into a sheet, `create_sheet` sets up the inventory columns, `get_sheet_rows` and `edit_sheet_rows` read and fill it, `mind_grep` finds past tool decisions, `create_artifact` saves the report.
- **Without Slate:** a spreadsheet with the columns in `references/inventory-and-decisions.md`, the finance export, admin consoles, and the browser's network panel or a page-source search for script domains.

## Procedure

1. **Set scope and goal.** Marketing only or full go-to-market; the outcome wanted (lower cost, cleaner data, readiness for growth). Write it at the top of the report.
2. **Build the inventory from three sources.** Finance export (every software vendor paid in 12 months, including card spend and tools billed through agencies), the login provider's app list, and the site's tags. Add a two-minute survey to the team: "Which tools do you use every week? Which do you pay for on a card?" Merge into one row per tool with the columns in the reference. Tools found in only one source are often the most interesting: paid but unknown, or loading on the site but no longer paid.
3. **Measure use.** Paid seats against seats active in the last 30 and 90 days. Utilisation = active ÷ paid. Cost per active user = annual cost ÷ active users. Flags: utilisation under 50%, no activity in 90 days, owner left the company, no owner. For usage-priced tools (email sends, contacts, API calls), compare the plan's limit with actual use.
4. **Map tools to jobs.** Use the job list in the reference (CRM, marketing automation, analytics, tag management, consent, CMS, SEO data, AI visibility, ads platforms, social scheduling, design, video, webinars, forms and chat, enrichment, reviews, project management, reporting). One primary tool per job. A second tool in the same job is an overlap candidate, not automatically waste: product email and marketing email in two tools can be right. Write the reason when two tools share a job.
5. **Trace the data flows.** For each pair of tools that share data: direction, method (native integration, automation tool, manual CSV), frequency, the field that matches records (email, company domain, user ID), and owner. Mark breaks: manual exports done weekly (count the hours), two tools writing the same CRM field, no single source for contacts or conversions, data held only in a tool nobody owns. Note tools holding personal data without a data processing agreement on file.
6. **Check the website's tags.** List every third-party script by domain and match it to a tool. Flag tags of tools no longer paid, unknown domains, duplicate libraries (two analytics or two chat widgets), and tags that load before consent where consent is required. Hand speed questions to `core-web-vitals-triage`.
7. **Find gaps.** Jobs the goals need that no tool covers, or that run on spreadsheets and copy-paste. Before proposing a purchase, check whether a tool already paid for has the feature on the current plan.
8. **Decide per tool** with the rules in the reference: keep, consolidate (into which tool, with migration effort), renegotiate (fewer seats, lower tier, annual terms), cut (with data export and tag removal), or investigate (data missing). Never cut a tool that holds the only copy of data or that another system reads from until the export and the replacement flow exist.
9. **Compute savings from the inventory.** Annual cost of cut tools plus seat and tier reductions, minus migration costs (hours at an agreed rate, months paying for both tools, new tool cost). Show gross and net. No target percentage before this step.
10. **Plan around renewals.** For each action: renewal date, notice deadline (often 30–90 days before renewal, as the contract says), owner, steps (export, migrate, remove tags, revoke access), and the check that it's done. Sort by notice deadline.

## Output

The inventory sheet plus a report.

```markdown
## Martech audit: <company>, <scope>, <date>
Tools: <n> (paid <n>, free <n>, unknown <n>). Annual spend: <amount> (source: <finance export, period>).
Net savings identified: <amount> a year (gross <amount>, migration <amount>). First notice deadline: <date>.

### Stack by job
| Job | Primary tool | Also doing this job | Note |

### Use and cost
| Tool | Owner | Annual cost | Paid seats | Active 30d | Utilisation | Cost per active user | Renewal | Notice by |

### Data flows and breaks
| From → To | Method | Matches on | Problem | Fix |

### Website tags
| Script domain | Tool | Paid? | Issue |

### Gaps
- <job>: <what's missing, current workaround, existing tool that may cover it>

### Decisions
| Tool | Decision | Reason | Saving a year | Effort | Owner | Do by |

### Not measured
- <tool>: <what's missing and who can provide it>
```

## Quality checks

- Every cost comes from the finance export or a contract, with the period stated.
- Utilisation is measured from admin data; unmeasured tools say "not measured".
- Each overlap has a written reason it is or isn't real.
- No tool is marked "cut" without checking what reads from it and where its data goes.
- Savings are net of migration cost and computed from the rows, not asserted.
- Every action has a notice deadline and an owner.
- Tags of cut tools are on the removal list, not just their invoices.

## Common mistakes

- **Starting from the list in someone's head.** Card-paid tools and old site tags never make that list.
- **Counting seats as use.** A paid seat with no login in 90 days is cost, not use.
- **Calling every overlap waste.** Two tools in one job can serve different audiences; check before consolidating.
- **Ignoring migration cost.** Replacing a tool takes weeks and often a period of paying for both.
- **Missing the notice period.** Auto-renewals lock in another year if notice wasn't given in time.
- **Cancelling the invoice, keeping the tag.** Scripts of dead tools still load, slow pages and may send data.
- **Buying for a gap a current tool already covers.** Check the plan's features first.

## Related skills

- `crm-data-hygiene`: clean the records once the CRM's role in the stack is clear.
- `tracking-plan`: define what each analytics tool should record.
- `core-web-vitals-triage`: measure what the site's tags cost in speed.
- `utm-governance`: consistent campaign tagging across the tools that read it.
- `attribution-analysis`: read where signups and deals come from once the data flows are fixed.
- `marketing-dashboard`: one view of the metrics once the data flows are fixed.
