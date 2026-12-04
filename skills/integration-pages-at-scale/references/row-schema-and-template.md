# Row schema and page template

## Integration Sheet columns

| Column | What goes in it | Required for a full page |
|---|---|---|
| partner | Name as the partner writes it | Yes |
| slug | `<partner>` in lowercase, hyphenated | Yes |
| category | CRM, email, analytics, payments… (matches the hub's categories) | Yes |
| status | native-live, beta, partner-built, platform-only (through an automation platform), api-only | Yes |
| built_by | You, the partner, or a third party | Yes |
| docs_url | Your setup or help page | Yes |
| partner_listing_url | The partner's marketplace or directory listing, if any | No |
| objects_synced | Records or data that move (contacts, deals, invoices, events) | Yes |
| direction | One-way (which way) or two-way, per object | Yes |
| frequency | Real-time, every N minutes, on demand | No |
| triggers_actions | What starts a sync and what it does | No |
| jobs | 2–4 trigger-and-result use cases for the pair | Yes (at least 2) |
| setup_steps | Numbered steps from the docs | Yes |
| setup_time | Realistic minutes, from the docs or a test | No |
| plan_required | Your plan and, if relevant, the partner's | Yes |
| limits | Rate limits, field-mapping limits, unsupported objects | No |
| proof | A customer using it, a quote, a metric the user supplied | No |
| faq | 3–5 questions from support tickets or sales calls | No |
| related | 3–5 related integrations (same category or used together) | Yes |
| main_query, volume, volume_checked | From keyword data | No |
| verified_by, verified_on | Product team reviewer and date | Yes |
| tier | full, hub-card, grouped | Yes |
| status_page | draft, approved, live, redirected | Yes |

Use-case rows use: use_case, audience (role or industry), problem, workflow steps, features used, integrations involved, proof (required), related use cases, verified_by, verified_on.

## Template: integration page

1. **H1**: "<You> + <Partner> integration".
2. **Answer first (40–80 words)**: whether it's native or partner-built, the main objects that sync and in which direction, the plan needed and the setup time. Filled only from verified fields.
3. **What you can do**: the 2–4 jobs, each as a short heading ("Create onboarding projects when deals close") and two sentences on trigger, result and who it helps.
4. **What syncs**: a table of object, direction and frequency.
5. **Set it up**: the numbered steps, short, with a link to the full docs page.
6. **Requirements and limits**: plans, permissions, known limits. Honest limits reduce support tickets and build trust.
7. **Proof** (only if a real customer, quote or metric exists).
8. **FAQ**: real questions from support and sales.
9. **Related integrations**: 3–5 cards from the `related` column.
10. **Call to action**: "Connect <Partner>" for users, "Start free" or "Book a demo" for evaluators; one primary action.

Titles: "<Partner> integration | <You>" or "<You> + <Partner>: <the main job>", under 60 characters. Meta descriptions name the main objects and the main job, so they differ across the set.

Structured data: BreadcrumbList on every page; FAQPage only where the questions are real and visible on the page.

## Template: grouped page (automation platform or API)

1. **H1**: "Connect <You> to <n> apps with <platform>".
2. What the platform does, which triggers and actions <You> exposes there, and the most-used recipes (from the platform's listing or your docs).
3. A searchable list of popular apps, without a page per app.
4. Link to the API docs for custom builds.

## Template: use-case page

1. **H1**: "<You> for <use case or audience>".
2. **Answer first**: the problem this audience has and how the product solves it, in two or three sentences.
3. **The workflow**: steps as the audience would run them, naming the features used.
4. **Proof**: the customer example or metric (required).
5. **Integrations involved**: links to their integration pages.
6. **FAQ** and one call to action.

## Distinctness test

Read three generated integration pages from the same category side by side. If they differ only in names and logos, the rows need more pair-specific data (jobs, objects, limits) or should be hub cards until they have it.

## Upkeep

- Product change log feeds the Sheet: a changed integration updates its row, and its page is regenerated.
- A retired integration's page redirects to its category with a note on the hub ("<Partner> is no longer supported; see <alternatives>").
- Quarterly review with the product team: status, new integrations, retired ones, docs URLs.
- Yearly: refresh jobs and proof; check partner logos against current brand rules.
