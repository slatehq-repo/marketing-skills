# Inventory columns, job list and decision rules

## Inventory columns (one row per tool)

| Column | What goes in it | Where it comes from |
|---|---|---|
| `tool` | Product name, plus vendor if different | Finance export, login provider, tags |
| `found_in` | finance / login provider / site tags / survey (all that apply) | Step 2 merge |
| `job` | One primary job from the list below; a second if it really does two | Owner, then checked |
| `owner` | One named person; "unknown" if nobody claims it | Owner, team survey |
| `users_team` | Which teams use it | Survey |
| `plan` | Plan or tier name | Admin console, invoice |
| `annual_cost` | Actual paid in the last 12 months (not list price), in one currency | Finance export |
| `billing` | Annual or monthly; card or invoice; which budget pays | Finance export |
| `paid_seats` | Seats or usage units paid for | Contract, admin console |
| `active_30d` / `active_90d` | Users with a login or action in the period | Admin console, login provider |
| `utilisation` | `active_30d ÷ paid_seats` | Calculated |
| `cost_per_active_user` | `annual_cost ÷ active_90d` | Calculated |
| `usage_vs_limit` | For usage-priced tools: use ÷ plan limit | Admin console |
| `renewal_date` | Next renewal | Contract |
| `notice_by` | Last day to give notice | Contract terms |
| `auto_renews` | yes / no | Contract |
| `reads_from` / `writes_to` | Tools it exchanges data with | Owner, integration settings |
| `personal_data` | Does it store personal data; data processing agreement on file? | Owner, legal |
| `site_tag` | Script domains it loads on the site, if any | Tag manager export, page fetch |
| `decision` | keep / consolidate / renegotiate / cut / investigate | Step 8 |
| `saving_a_year` | Net, after migration cost | Step 9 |
| `notes` | Why it exists, known problems | Owner, past decisions |

## Job list

Assign each tool one primary job. Jobs without a tool, or with more than one, are where the findings are.

- **Records and lifecycle**: CRM; marketing automation and email; customer data platform; enrichment; consent and preference management.
- **Measurement**: web and product analytics; tag management; attribution and campaign tracking; reporting and dashboards; AI visibility tracking; rank tracking and SEO data.
- **Channels**: ads platforms and their management tools; social scheduling and listening; webinars and events; community; reviews; affiliate and partner tracking; outreach.
- **Site and content**: CMS and hosting; forms, chat and scheduling; experimentation and personalisation; search and SEO tools; design; video; digital asset storage; writing and AI assistants.
- **Work**: project and request management; approvals; internal knowledge base.

## Decision rules

| Decision | When | Before acting |
|---|---|---|
| **Keep** | Owned, used (utilisation 70% or more), does a job nothing else does, data flows work | Note the next review date |
| **Renegotiate** | Used but over-provisioned: utilisation under 70%, a tier above what's used, monthly billing for a tool kept for years | Count seats to remove from login data; ask for the lower tier or annual terms before the notice date |
| **Consolidate** | Two tools in the same job and one covers what the team uses in the other (list the features actually used, not the feature pages) | Migration plan: data export, rebuilt automations, training, and the months both are paid |
| **Cut** | No active users in 90 days and nothing reads from it, or a duplicate after consolidation, or a tool of a finished project | Export its data, find every system that reads from it, remove its site tags, revoke access, give notice in time |
| **Investigate** | Owner unknown, usage not measurable, or the job unclear | Find the owner within two weeks; if nobody claims it before notice is due, plan to cut |

Rules of thumb, to confirm with the team:
- A tool with no owner is a cut candidate by default; someone who needs it will claim it.
- Prefer fewer tools in the records-and-measurement jobs, where every extra tool is another copy of the truth. Channel tools can be more specialised.
- One source of truth per data type: contacts in the CRM, sessions and conversions in analytics, campaign spend in each ad platform. Everything else reads from those.
- A tool that writes to the CRM gets a written list of the fields it may change.

## Savings arithmetic

```text
Gross saving a year = sum(annual_cost of cut tools)
                    + sum(seats removed × price per seat)
                    + sum(tier downgrades)
Migration cost      = sum(hours × agreed hourly rate)
                    + months paid for both tools × monthly cost
                    + any new tool's cost
Net saving, year one = gross − migration cost
```

Report gross, migration cost and net separately. Year one can be negative for a consolidation that pays back in year two; say so instead of hiding it.

## Team survey (two minutes)

1. Which tools do you use at least once a week for your work?
2. Which tools do you pay for yourself or on a team card?
3. What do you copy between tools by hand, and how often?
4. Which report or number do you not trust, and why?
5. What do you do in a spreadsheet that you think a tool should do?
