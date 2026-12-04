---
name: seo-regression-monitor
description: "Watches the pages that matter for the deploy that quietly breaks SEO: a noindex left over from staging, a canonical pointing elsewhere, structured data dropped, a title reset to the template default, robots.txt blocking a section, a key page turning into a redirect or a 404. Keeps a field-by-field baseline per page, compares on a schedule and after each release, alerts only on new critical changes, lets planned changes through and checks the traffic impact when something breaks. Use when someone asks to monitor key pages, catch SEO regressions, run a post-deploy SEO check, get alerted when noindex or canonicals change, or watch schema and robots.txt over time. Requires Slate (slatehq.com): scheduled page checks and alerts."
license: MIT
compatibility: "Requires Slate: scheduled runs and alerts are in the Slate app. One-off checks can also run through the Slate MCP server. Without Slate, the comparison works once by hand; continuous monitoring needs a scheduler, a baseline store and alerts you build yourself."
metadata:
  title: "SEO regression monitor"
  category: "SEO: technical"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "web_research, seo_page_audit, query_pages, import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, save_recipe, run_recipe (Slate MCP); Schedules, Web research, Page audit, Sheets and Search Console page data in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/seo-regression-monitor"
  author: "Slate"
  version: "1.0.0"
---

# SEO regression monitor

Catches the release that breaks search visibility before it costs a month of traffic. It records a baseline of the signals that decide whether a page can rank (status, robots directives, canonical, title, H1, structured data, hreflang, main content) for a short list of key pages, re-checks them on a schedule and after deploys, and raises an alert only when something new and serious changes. Planned changes go on an allowlist, so the team doesn't learn to ignore the alerts.

> **Requires Slate.** This skill runs on scheduled checks of your key pages, with alerts when something changes, from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (scheduled runs and alerts aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Alert us if a deploy adds noindex", "monitor our key pages for SEO changes", "SEO regression testing", "post-deploy SEO check", "tell me if the canonical or schema changes", "watch robots.txt".
- Sites that ship often, sites with several teams editing templates, and the months after a migration or redesign.
- Not for a one-time full check of the technical layer: use `technical-seo-audit`.
- Not for working out why traffic already fell: use `traffic-drop-diagnosis`.
- Not for rankings over time: use `keyword-tracker-setup`.
- Not for speed: use `core-web-vitals-triage`.

## What you need

Required:
- **Key URLs**, 20 to 100: homepage, pricing, signup or demo, the top 20 pages by organic clicks, and one or two pages per template. Plus robots.txt and the main sitemap.

Ask for, or assume and state:
- **Release rhythm**: daily, weekly or ad hoc. It sets the schedule.
- **Alert route and owners**: who gets critical alerts and who owns each template. Default: the person setting it up.
- **Planned changes**: redesigns, title tests or migrations coming up, for the allowlist.
- **Staging URL** (optional): checking it before a release catches problems before they ship.

## Data and tools

- **In Slate:** Schedules run the check daily and after release windows and send the alerts; Web research reads each key URL; Page audit returns metadata, canonical, robots directives and structured data per URL; Sheets hold the baseline, one row per URL; Search Console data on the Pages screen shows whether a regression has cost clicks.
- **With the Slate MCP server:** for one-off runs, `web_research` with `action: "scrape"` and `seo_page_audit` with `output_type: "json"` per key URL; `import_csv_to_sheet`, `get_sheet_rows` and `edit_sheet_rows` to store and read the baseline; `query_pages` with `view: "timeseries"` for the clicks on an affected page; `save_recipe` and `run_recipe` to save the check so anyone can rerun it on demand. Scheduling and alerts aren't available through MCP yet; set them up in the Slate app.
- **Without Slate:** any agent can run the baseline and one comparison by hand with raw fetches (`curl -sI` and `curl -sL`). Monitoring needs what Slate provides: a scheduler, a stored baseline and alerts. Rebuilding that means a CI job or cron task that fetches the pages, a datastore for baselines and a notification channel, which this skill doesn't supply.

## Procedure

1. **Pick the key URLs.** Use the list above; add any page that has broken before. Name an owner per template.
2. **Capture the baseline.** For each URL record: status code, redirect hops and final URL, `X-Robots-Tag` header, meta robots, canonical, title, meta description, H1, the set of structured data `@type` values plus key properties (for example an Offer's price), the hreflang set, main-content word count and body internal-link count. For the site: robots.txt rules, sitemap reachable, sitemap URL count, key URLs still listed. Date the baseline and store it in a Sheet.
3. **Write the rules.** Use the table in Decision rules. Agree on the alert route for each severity.
4. **Set the allowlist.** Planned changes (new titles, a template rebuild, a URL move) with the page, the field, the expected value and an end date.
5. **Schedule it.** Daily for the key URLs, plus a run straight after each usual release window; a staging run before big releases if staging is reachable.
6. **Compare each run.** Normalise first: lowercase hosts, drop tracking parameters and fragments, trim whitespace, ignore dynamic tokens (nonces, timestamps, cache-busting strings). Retry any 5xx or timeout twice, a few minutes apart, before treating it as real. Compare structured data by its set of types and key properties, not by exact text.
7. **Alert on new problems only.** One alert per new critical issue, with old and new values; a short daily reminder while it stays open; nothing for issues on the allowlist.
8. **Triage.** Confirm on the live page (raw HTML and headers), check whether the change was planned, find the cause (template, plugin, CMS setting, tag manager, CDN rule), fix, rerun the check and close the alert.
9. **Check impact.** After a confirmed critical issue, compare the affected pages' clicks before and after in Search Console data. Search Console runs two to three days behind, so check again a week later.
10. **Review monthly.** Update the key URL list (new top pages, retired ones), prune rules that only produce noise, and refresh the baseline after approved changes. Never refresh the baseline to silence an open alert.

## Decision rules

| Severity | Change | Response |
|---|---|---|
| Critical | noindex added (meta tag or header); robots.txt now blocks a key path or the whole site; status changes from 200 to 4xx or 5xx (after retries); an unplanned redirect on a key URL; canonical removed or pointing to another URL; sitemap unreachable or key URLs dropped from it; all structured data gone from a template; title empty, reset to a template default or identical across templates | Alert at once; fix the same day |
| Warning | Title or H1 changed without a plan; meta description removed; a structured data type or required property removed; hreflang set changed; main content down more than 30%; body internal links down more than 30%; sitemap URL count down more than 10% | Review within a week |
| Info | Structured data added; small copy edits; meta description edited | Log only |

- A change on an allowlisted page and field, within its dates, is not an alert.
- One template causing the same change on many URLs is one alert, listing the URLs.
- Lab speed scores are noisy from run to run; leave speed to `core-web-vitals-triage` rather than alerting on each run.

## Output

The baseline Sheet:

```markdown
| URL | Template | Owner | Status | Final URL | Robots (meta / header) | Canonical | Title | H1 | Schema types | Hreflang | Words | Body links | Baseline date |
```

Each alert:

```markdown
**[CRITICAL] noindex added: <URL> (<template>)**
- Field: meta robots. Was: <index, follow>. Now: <noindex>. First seen: <date, time>.
- Also affected: <n> URLs on the same template: <examples>
- Planned? <no / allowlist entry>
- Likely cause: <template, plugin, CMS setting>
- Fix: <specific action>. Owner: <name>
- Impact check: <clicks before vs after, once Search Console data is in>
```

A short weekly summary: checks run, alerts raised and closed, open issues, allowlist entries expiring.

## Quality checks

- Every alert shows the old value, the new value and when it was first seen.
- No critical alert fires on a single failed fetch; 5xx and timeouts were retried.
- Allowlisted changes didn't alert; expired allowlist entries were removed.
- The baseline was refreshed only after approved changes, never to clear an open alert.
- Impact statements cite Search Console data with dates, or say the data isn't in yet.
- Every key URL has an owner who receives its alerts.

## Common mistakes

- **Watching too many pages.** Thousands of URLs bury the alerts that matter; start with 20 to 100.
- **Alerting on every change.** Copy edits aren't regressions. Alert on what blocks indexing or ranking.
- **Text comparisons of whole pages.** Timestamps and tokens change on every load; compare fields.
- **Checking only meta tags.** noindex in an HTTP header or a robots.txt rule breaks pages just as well.
- **No allowlist.** A planned redesign floods the channel and teaches people to ignore alerts.
- **Treating the alert as the fix.** Close the loop: confirm, fix, rerun, check impact.

## Related skills

- `technical-seo-audit`: set a clean starting state before monitoring it.
- `traffic-drop-diagnosis`: when a regression has already cost traffic.
- `schema-markup-generator`: restore structured data a release removed.
- `site-migration-seo-plan`: closer monitoring during a move.
- `scheduled-routines`: other recurring checks in the same workspace.
