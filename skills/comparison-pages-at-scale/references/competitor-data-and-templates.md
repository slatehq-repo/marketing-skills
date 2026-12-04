# Competitor data and page templates

## Competitor Sheet (one row per competitor)

| Column | What goes in it | Rule |
|---|---|---|
| competitor | Name | As the company writes it |
| domain | Root domain | |
| positioning | One sentence from their homepage, in their words | Quote, with source URL |
| best_for | Who they serve best (segment, size, use case) | From their site and your sales notes |
| plans_prices | Each plan: name, price, billing unit, billing period | Source URL and check date in the next two columns |
| pricing_source, pricing_checked | URL and date | Re-check quarterly |
| limits | Seat minimums, usage caps, plan-gated features | Each with a source |
| key_features | The 5–10 capabilities buyers compare | "Not listed (as of date)" unless docs confirm absence |
| integrations | Native integrations that matter to your buyers | From their integrations page |
| where_they_win | At least three honest strengths vs you | Required before a page ships |
| switching_triggers | Recurring reasons customers leave them | Each with evidence: links, counts, dates |
| migration_path | Export steps in their product, import steps in yours, realistic time | Tested if possible |
| review_themes | Praise and complaint themes, if you have review exports | Pasted by the user; note the source and period |
| last_verified, verifier | Date and person | Pages show this date |

Switching triggers to look for: pricing jumps at seat thresholds, forced annual billing, overage fees, missing export, long cancellation windows, usage caps, plan-gated basics (SSO, API), support limits on lower plans, a missing integration, a feature that was removed. A trigger needs several independent mentions in the last 12 months and confirmation on the competitor's current pages before it's used.

## Page Sheet (one row per page)

| Column | What goes in it |
|---|---|
| page_type | vs, alternatives, pair |
| competitors | One for vs and alternatives; two for pair |
| primary_keyword, secondary_keywords | From the demand pull |
| slug, title, meta_description | Title under 60 characters, naming both products or "<competitor> alternatives" |
| listed_tools | Alternatives pages: 4–7 real options, including you at the position you honestly earn for the page's main trigger |
| pricing_maths | Computed monthly cost on each product at the team sizes that matter, from published prices |
| draft | Workflow output |
| claims_checked, legal_ok, status, qc_notes | Review state |

## Claim rules

- Every claim about a competitor points to a verified cell; nothing comes from memory.
- "Not listed on their pricing page (as of <date>)" is different from "doesn't have"; use the second only when their docs or a trial confirm it.
- State what changed, not why ("moved SSO to the Enterprise plan", not "because they're moving upmarket").
- Keep their facts, your interpretation and your recommendation in separate sentences.
- No competitor logos or product screenshots; use text and your own product's screenshots.
- Comparative advertising rules in many markets require objective, verifiable, like-for-like comparisons; legal checks the template and any new claim type.

## Template: "[You] vs [Competitor]"

1. **H1**: "<You> vs <Competitor>: <the one-line difference>".
2. **Verdict (first 50 words)**: one sentence on when the competitor is the better pick, one on when you are.
3. **At a glance table**: 6–10 rows buyers care about; each competitor cell sourced. Use words ("from <price> per seat", "export as CSV") rather than bare ticks.
4. **Pricing maths**: monthly cost on each product at the chosen team sizes, the plan each team would need, and the yearly difference. Source and check date under the table.
5. **Why teams switch**: the verified switching triggers, written as facts.
6. **Where <Competitor> is the better choice**: at least three items.
7. **How to switch**: numbered export and import steps with a realistic time.
8. **FAQ**: 3–5 questions in buyers' words (from sales calls, forums, AI prompts).
9. **Call to action** matching the page ("Import from <Competitor>", "Compare plans").
10. "Last checked <date>" near the top or the table.

## Template: "[Competitor] alternatives"

1. **H1**: "<Competitor> alternatives" with the main reason people look ("… for teams that need <trigger>").
2. **Opening**: the 2–3 most common switching triggers in plain words, then a one-line summary of the list.
3. **How we picked**: 3–5 criteria that match those triggers.
4. **The list**: 4–7 tools, each in a self-contained block: one-line verdict, best for, trade-off, starting price (sourced), one specific detail. Place yourself where you honestly rank for the page's main trigger; an alternatives page that puts you first for every need reads as an ad.
5. **Comparison table** across the listed tools on the criteria.
6. **FAQ** and a call to action.

## Template: third-party pair "[A] vs [B]"

Use only where you can be neutral and have verified data on both. Same structure as the vs template, with the verdict naming who each suits, and a short closing section on where your product fits as a third option. One page per pair, canonical to the more searched order.

## Re-verification

- Quarterly: prices, plans and limits for every competitor row.
- On change: whenever a competitor announces pricing or packaging changes.
- Yearly: full refresh of positioning, features, triggers and migration steps.
- After each update, regenerate affected pages and change the visible "last checked" date.
