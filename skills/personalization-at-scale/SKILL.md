---
name: personalization-at-scale
description: "Writes a personal first line for every prospect on an outreach list from what is public and checkable: the person's own published work on the open web (bylined articles, talks, podcast pages), dated company news and launches, open roles on the company's careers page, and how the company describes itself. Each line links the observation to the problem the email is about, carries its source and date, gets a grade, and falls back to an honest role-level line when nothing specific exists. Runs in a sheet, piloted on ten rows before the rest. Use when someone asks for personalised first lines, icebreakers, custom openers for a list, personalisation at scale, or to make outbound feel one-to-one. Requires Slate (slatehq.com): Sheets and web research (LinkedIn profiles and posts aren't read)."
license: MIT
compatibility: "Requires Slate's Sheets and web research, in the Slate app or through the Slate MCP server, plus Brand Kit. LinkedIn profiles and posts are not in Slate yet: paste any you have. Without Slate, a spreadsheet and the agent's web search work for lists of a few dozen."
metadata:
  title: "Personalization at scale"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Sheets, Workflows, Web research and Brand Kit in the Slate app; list_grids, create_sheet, import_csv_to_sheet, edit_sheet_rows, manage_sheet_columns, execute_sheet, get_sheet_execution_state, get_sheet_rows, web_research, get_brand_context (Slate MCP). LinkedIn data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/personalization-at-scale"
  author: "Slate"
  version: "1.0.0"
---

# Personalization at scale

One opening line per prospect, written from something true, recent and checkable, and tied to the reason for the email. The line comes with its source link, its date and a grade, so a reviewer can check the best lines in seconds and see which rows fell back to an honest role-level opener. Generic "AI personalisation" invents compliments about posts nobody read; this skill researches each company once, each person only when it's worth it, and would rather write a plain line than a false one. Slate doesn't read LinkedIn profiles or posts yet, so the research uses the open web, and anything from LinkedIn comes only from notes you paste.

> **Requires Slate.** This skill runs on Sheets and web research from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Write personalised first lines for these 300 leads", "icebreakers for this list", "custom opener per prospect", "make our outbound feel one-to-one", "grade the first lines in this campaign".
- After the list is built and the email is written, before sending.
- Not for the email itself: use `cold-email-sequence` (the line opens that email).
- Not for a full page on one account: use `account-research-brief`.
- Not for finding contact details: use `lead-enrichment`.
- Not for watching accounts for new events every week: use `buying-signals-monitor`.

## What you need

Required:
- **The list**: name, title, company, company domain; email if you have it. A LinkedIn URL can stay in the sheet as an identifier, but it isn't read.
- **The email the line opens**, or at least its problem sentence. The line has to lead into it.

Ask for, or assume and state:
- **Tier per row**: who deserves person-level research. Default: tier 1 and 2 accounts get person research, tier 3 gets company-level only.
- **Pasted notes**: anything the team already knows per person (a conversation at an event, a post they read themselves). Optional.
- **Windows**: person's own work within 12 months, company news within 6 months. Defaults.

## Data and tools

- **In Slate:** Sheets hold one row per prospect and can run a published workflow on every row: search, read the source pages, write the line and grade it. Run it on ten rows first, check them, then the rest. Web research reads the company's homepage, newsroom and careers page and searches Google for news, talks and articles. Brand Kit gives the product, audience and problems, so the bridge from observation to problem uses your positioning.
- **With the Slate MCP server:** `create_sheet` or `import_csv_to_sheet` to load the list; `manage_sheet_columns` to add columns, including a workflow column; `execute_sheet` with `scope: "column"`, `selectionMode: "first_rows"` and `rowLimit: 10` for the pilot, then `"remaining_rows"`, and `"failed_rows"` only for retries; `get_sheet_execution_state` to follow the run; `get_sheet_rows` to read the lines; `edit_sheet_rows` (`mode: "update"`) to fix lines by hand. `web_research` with `action: "google_search"` and `action: "scrape"` when researching rows yourself; `get_brand_context` for the problem statements.
- **Without Slate:** a spreadsheet and the agent's web search and fetch, in batches of about 20 rows.

LinkedIn profiles, posts and activity aren't available in Slate yet, and plain web fetches can't read them. Don't scrape LinkedIn. If someone on the team has read a post or profile, they can paste the relevant fact into the notes column, and the line is graded like any other source and marked "from pasted notes".

## Procedure

1. **Get the bridge first.** Write the email's problem in one sentence ("invoice approvals stall when volume grows faster than the AP team"). Every line must lead into it. If there's no email yet, write it with `cold-email-sequence` first.
2. **Load the list into a sheet.** Columns: name, title, company, domain, email, tier, pasted notes, company fact, company source, company date, person fact, person source, person date, first line, grade, bridge, status. Dedupe on email; group rows by domain so each company is researched once.
3. **Research each company once.** Homepage (how they describe themselves, in their words), newsroom or blog (the latest dated item), careers page (open roles tied to the problem), and a Google search of the company name with announces, launches, raises, acquires, appoints. Keep at most one fact: the most recent one that relates to the problem, with URL and date. Nothing within 6 months: keep a fact from the company's own pages that relates to the problem (a product line, a market, a stated customer type).
4. **Research the person, tier 1 and 2 only.** Search their full name with the company name and "podcast", "webinar", "talk", "wrote" or "interview". Confirm it's the same person: name, company and role must appear on the page. Keep the title of the work, the URL and the date, within 12 months. Don't claim to have read, watched or heard it; quote only what the page itself shows (its title or summary).
5. **Write the line.** Observation + bridge, under 25 words, reading naturally after "Hi {first name},". Prefer person over company over role. Vary the openings: no more than one line in five may start with the same two words.
   - Person: "Your talk at <event>, '<title>', is close to what this note is about: approvals that don't scale with the team."
   - Company: "Northwind opened a Lisbon office in March (newsroom), and a second time zone is usually when invoice approvals start waiting overnight."
   - Role: "Finance leads at 200-person software companies often approve invoices from the inbox until volume forces a change."
6. **Grade every line.**
   - **P (person):** about the person's own public work, sourced, dated within 12 months, bridged.
   - **C (company):** a dated company event within 6 months, or a specific fact from the company's own pages, bridged.
   - **R (role):** an honest line about the role and company type, claiming no research.
   - **X (reject):** unverifiable, outside its window, flattery without a bridge, personal, based on tracking, or possibly about a different person or company. Never sent.
   Aim for P or C on tier 1, C on tier 2; R is fine for tier 3. An honest R line beats a weak P line.
7. **Pilot, then run.** Run ten rows, read every line against its source, fix the instructions, then run the rest. Before a large run, state rows × cost per row so the spend is approved knowingly. Retry only failed rows.
8. **Review.** A person opens the source of every P line for tier 1 accounts and one row in ten of the rest. Render five rows inside the email to check the merge. Mark rows needing judgement (sensitive news such as layoffs or an executive leaving, uncertain identity) "human review".
9. **Hand over.** Export or connect the first-line column to the sending tool. Once the campaign ends, clear the research columns you no longer need; keep the line and its source only as long as the campaign needs them.

## Output

The sheet, plus a short summary.

```markdown
## First lines: <campaign>, <date>
Rows: <N> · Companies researched: <N> · Bridge: "<problem sentence>"
Grades: P <N> · C <N> · R <N> · X <N> (not used) · Human review: <N>
Windows: person 12 months, company 6 months · LinkedIn: not read (<N> rows used pasted notes)

| Name | Company | First line | Grade | Source (URL, date) | Bridge |
```

## Quality checks

- Every P and C line has a working URL and a date inside its window.
- Every line leads into the email's problem; none is a free-standing compliment.
- No line mentions family, health, appearance, home, hobbies or politics.
- No line mentions site visits, email opens, profile views or anything else from tracking.
- No line claims the sender read, watched or attended something.
- Openings vary; no two-word start is used by more than one line in five.
- Identity was confirmed for every person-level fact.
- X rows are blank or replaced with R lines, never sent.

## Common mistakes

- **"Loved your recent post!"** Unverifiable, and the reader knows it was generated. Write a line you can source or an honest role line.
- **Trivia.** A school or hometown has nothing to do with the email; it reads as creepy, not personal.
- **Old news as new.** "Congrats on the raise" for a round 14 months ago.
- **Same-name mix-ups.** Research about a different Priya Raman is worse than none.
- **Researching every person deeply.** Spend the effort on tier 1; one company fact serves everyone at that company.
- **A line with no bridge.** An observation that doesn't lead to the problem is a compliment, and compliments get ignored.
- **Running the whole list before reading the pilot.** Ten rows show whether the instructions work.

## Related skills

- `cold-email-sequence`: the email each line opens.
- `linkedin-outreach-campaign`: use the lines in LinkedIn messages too.
- `abm-target-list`: the tiers that decide how deep the research goes.
- `account-research-brief`: a full page for the accounts that matter most.
- `lead-enrichment`: names, titles and verified emails before this step.
- `buying-signals-monitor`: fresh company events over time.
