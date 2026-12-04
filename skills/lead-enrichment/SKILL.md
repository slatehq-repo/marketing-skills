---
name: lead-enrichment
description: "Adds company and contact data to a lead or account list without guessing: cleans and dedupes the list, picks the fields the list's purpose needs, fills each one from the company's own site and public sources with the source link, a confidence level and the date, pilots on ten rows before the full run, and hands the fields web research can't fill reliably (work emails, direct phones, headcount, revenue, detected tech stack, LinkedIn data) to a dedicated data provider instead of inventing them. Use when someone asks to enrich a lead list, add company data to a CSV, fill in missing fields, research every company on a list, add industry, country or pricing model to accounts, or clean a list before outreach. Requires Slate (slatehq.com): Sheets with AI columns and web research."
license: MIT
compatibility: "Requires Slate: Sheets (an AI column runs on every row) and web research, in the app or through the Slate MCP server. Work emails, direct phones, headcount, revenue, detected technographics and LinkedIn profile data need a dedicated data provider; they are not in Slate."
metadata:
  title: "Lead enrichment"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, list_grids, create_sheet, import_csv_to_sheet, get_sheet, manage_sheet_columns, execute_sheet, get_sheet_execution_state, get_sheet_rows, edit_sheet_rows, list_workflows, save_workflow, publish_workflow, web_research (Slate MCP); Sheets, Workflows, Web research and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/lead-enrichment"
  author: "Slate"
  version: "1.0.0"
---

# Lead enrichment

Turns a raw list of companies or people into one a team can route, score and write to: clean domains, no duplicates, and the handful of fields the list is for, each with the page it came from, a confidence level and the date it was checked. It fills what public sources state (what the company sells, who it sells to, its pricing model, headquarters country, open roles, recent news) and says plainly which fields need a paid data provider. A generic prompt fills every cell, including the ones it guessed; this skill writes "unknown" when the source is silent, never guesses an email, and pilots ten rows before spending on the whole list.

> **Requires Slate.** This skill runs on Sheets (an AI column researches every row of your list) and web research from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Enrich this lead list", "add company data to this CSV", "fill in industry and country", "research every company on this list", "which of these accounts sell to enterprise?", "clean this list before we send".
- Before scoring, tiering, routing or personalising a list.
- Not for building the account list from scratch: use `abm-target-list`.
- Not for a general research pipeline over any kind of list (pages, vendors, keywords): use `sheet-enrichment-pipeline`.
- Not for timely triggers at accounts (hiring, funding, launches): use `buying-signals-monitor`.
- Not for a deep brief on one account: use `account-research-brief`.

## What you need

Required:
- **The list**: a CSV or sheet with at least a company domain or name per row; for people, a name plus company domain.
- **What the list is for**: outreach, account tiering, lead scoring, routing or personalisation. The purpose picks the fields.

Ask for, or assume and state:
- **Fields**: default to the core set for the purpose in `references/field-guide.md`; at most 8–12 fields. Each needs a definition and allowed values (your industry list, your segment bands).
- **ICP rules**, if a fit column is wanted. Default to Brand Kit's ICP.
- **Suppression**: customers, open deals, competitors and do-not-contact domains to remove first.
- **Provider access**: whether the team has an email finder or data provider for the fields web research can't fill.

## Data and tools

- **In Slate:** Sheets hold the list; an AI column runs a published workflow on every row (for example: read the homepage, about and pricing pages for a domain and return the field with its source URL and confidence), with a pilot on the first rows before the rest. Workflows build that per-row research step. Web research reads pages and Google results for one-off checks and news. Brand Kit gives your ICP and audiences for the fit column. Work emails, phones, headcount, revenue, detected technographics and LinkedIn data aren't in Slate. If the list is for a Slate Outreach campaign, Outreach (app only) finds people at the target companies and their work emails, checked before sending, as part of the campaign: use `linkedin-outreach-campaign`.
- **With the Slate MCP server:** `get_brand_context` for the ICP. `list_grids` or `create_sheet` for a grid, then `import_csv_to_sheet` with `gridId`, `csvContent` and `destination: "new_sheet"`; `get_sheet` for column IDs. `list_workflows`, `save_workflow` and `publish_workflow` for the per-row research workflow (only published workflows run in sheets). `manage_sheet_columns` with `action: "add"` and a column of `kind: "workflow"` whose `config_json` holds the workflow ID and its input bindings. `execute_sheet` with `action: "run"`, `scope: "column"`, `selectionMode: "first_rows"` and `rowLimit: 10` for the pilot, then `selectionMode: "remaining_rows"`, and `"failed_rows"` for retries; `get_sheet_execution_state` for progress; `get_sheet_rows` to check values; `edit_sheet_rows` with `mode: "update"` for fixes. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` to test the extraction on one domain first, and `action: "google_search"` for news. Runs use workspace credits.
- **Without Slate:** a spreadsheet and the agent's web search and fetch, in batches of 20–50 rows, writing the same value, source, confidence and date columns. For provider fields, an email finder with verification or a B2B data provider.

## Procedure

1. **Fix the purpose and fields.** Write the purpose in one line and choose fields from `references/field-guide.md`. For each: definition, allowed values, where it comes from (web research or provider) and what "unknown" means. Drop any field nobody will use to route, score or write.
2. **Clean the input.** Normalise domains (lowercase; no protocol, `www.` or path). Dedupe companies by domain and people by email, else full name plus domain. Remove suppressed rows and say how many. Rows with personal addresses (gmail.com, outlook.com and similar) carry no company: mark them and ask whether to drop them. Keep the original row ID.
3. **Load and check.** Import into a sheet and confirm the row count matches the source exactly.
4. **Write the extraction.** One AI column per field, or one structured extraction per company that fills several fields. Each returns four things: the value, the source URL, a short quoted line from the page for key fields, and a confidence level. Rules in the prompt: use the company's own pages first; pick only from the allowed values; return "unknown" when the page doesn't say; never infer a fact from the company name alone.
5. **Pilot ten rows.** Check every value against its source by hand. Pass mark: 9 of 10 correct on each core field and no invented values. Below that, tighten the prompt (name the pages to read, narrow the allowed values) and pilot again. State the cost before the full run: rows times columns.
6. **Run the rest**, then retry failed rows only. Never rerun rows that already succeeded.
7. **Check quality.** Per field: fill rate, confidence split, and a spot check of 5% of rows (at least 10). Values that conflict with data the user or CRM supplied go in a "suggested" column; never overwrite their data.
8. **Hand off provider fields.** List the fields and rows that need a provider and export a CSV with the keys a provider needs (domain, company name, full name). Never fill these from patterns: no "first.last@" guesses, no personal emails, no phone numbers from random pages.
9. **Deliver** the sheet and a summary: rows in, rows out, duplicates and suppressions removed, fill rate and confidence per field, what needs a provider, and when to refresh (titles and roles after 90 days, company facts after 180).

## Output

The enriched sheet plus a short summary.

Sheet columns: original columns, then per field `<field>`, `<field>_source`, `<field>_confidence`; `evidence` for key fields; `enriched_on`; `needs_provider` (which fields); `notes`.

```markdown
## Lead enrichment: <list name>, <date>
Purpose: <outreach / tiering / scoring>. Rows: <in> in, <out> out (<n> duplicates, <n> suppressed, <n> personal addresses).

### Fields
| Field | Filled | High | Medium | Low | Unknown | Source type |

### Needs a data provider
| Field | Rows | Why web research can't fill it |

### Pilot
<10 rows checked, <n> errors, what changed in the prompt>

### Next
Refresh dates, and which skill uses the list next.
```

## Quality checks

- Every filled value has a source URL and a date; key fields have a quoted line.
- "Unknown" is used wherever the source is silent; no field is filled from the company name alone.
- No guessed or pattern-built email, no personal email or phone anywhere in the sheet.
- Row count in equals row count out plus the removed rows, each with its reason.
- User- and CRM-supplied values were not overwritten.
- Low-confidence values are flagged and excluded from routing and personalisation.

## Common mistakes

- **Enriching everything.** Forty columns nobody uses cost credits and hide the ten that matter. Start from the list's purpose.
- **Guessing emails.** Pattern guesses bounce and hurt the sending domain. Use a finder with verification, or leave the cell empty.
- **Trusting one source.** A directory listing from three years ago isn't today's headquarters. Prefer the company's own pages and record the date.
- **"Unknown" written as "no".** A site that doesn't mention pricing isn't proof of no pricing page. Keep unknown distinct.
- **Skipping the pilot.** A prompt that misreads one page type fails on a thousand rows. Check ten by hand first.
- **Overwriting CRM data.** Enrichment suggests; the system of record decides.

## Related skills

- `abm-target-list`: build and tier the account list this enriches.
- `lead-scoring-model`: turn the enriched fields into fit and behaviour scores.
- `buying-signals-monitor`: watch the enriched accounts for timely triggers.
- `personalization-at-scale`: write first lines from the enriched list.
- `crm-data-hygiene`: fix duplicates and missing fields in the CRM itself.
- `sheet-enrichment-pipeline`: the same Sheets mechanics for any research list.
