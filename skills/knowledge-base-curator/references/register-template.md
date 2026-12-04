# Register template

One row per entry. Keep entries atomic: one fact, one claim or one piece of proof. A paragraph of messaging is several entries.

## Columns

| Column | What goes in it | Example (illustrative) |
|---|---|---|
| `id` | Stable ID by type and number; never reused | `CLM-014`, `FCT-003`, `PRF-021`, `BND-002` |
| `type` | fact, claim, proof, boundary | claim |
| `topic` | Product area or theme, from a short fixed list | reporting |
| `wording` | The exact approved text, as it may appear in copy | "<customer> cut weekly reporting time from <x> hours to <y>." |
| `short_form` | An approved shorter version, if any | "Reporting in minutes, not hours" (only with the full claim nearby) |
| `scope` | Who, when, how measured, sample size, conditions | One customer, <period>, measured by their ops team, self-reported |
| `source` | Knowledge Base file name and page, or URL | `<file>.pdf`, p. 4 |
| `evidence_date` | Date the evidence was produced (not the date it was registered) | <date> |
| `permission` | For customers: name / logo / quote / case study only / anonymous, with the record of consent | Name and quote; no logo; email from <contact>, <date> |
| `owner` | The person who keeps it true | <name>, product marketing |
| `approved_by` | Name and date of approval | <name>, <date> |
| `review_by` | Next review date, from the periods below | <date> |
| `status` | approved, needs source, pending approval, expired, retired | approved |
| `used_in` | Where it appears: URLs, deck names and slide numbers, ad IDs, prompt sets | /pricing; Sales deck v<n> slide 6 |
| `replaces` / `replaced_by` | Links between old and new versions | `CLM-009` |
| `notes` | Limits on use, required disclosure, conflicts | "Say 'up to'; footnote the sample" |

## Statuses

- **approved**: has evidence, scope, approver and a future review date. The only status writers may use.
- **pending approval**: evidence on file, wording agreed, waiting for the approver.
- **needs source**: in use or proposed, no evidence on file. Not usable; listed in every review until it gets a source or is retired.
- **expired**: past its review date without fresh evidence. Not usable until renewed.
- **retired**: no longer true or no longer allowed (product changed, customer withdrew permission, competitor changed). Kept for history with its replacement.

## Review periods (defaults)

| Entry | Review every | Also review when |
|---|---|---|
| Pricing and plan limits | 90 days | Any pricing change |
| Product capabilities and integrations | Each release, at most 90 days | A feature is removed or renamed |
| Company facts (founding, locations, headcount band, funding) | 12 months | Funding, office or leadership change |
| Customer counts and usage numbers | 6 months | A milestone is announced |
| Customer results and quotes | 12 months | The customer churns, changes name or asks to withdraw |
| Survey and research statistics | 12 months from the evidence date | A newer edition exists |
| Comparisons with competitors | 90 days | The competitor ships, reprices or rebrands |
| Awards and rankings | Name the year in the wording; retire after 24 months | — |
| Security and compliance (certifications, audits) | At each certificate's expiry | Scope changes |
| Boundaries ("we don't…", "never say…") | 12 months | Product or policy change |

## Claim rules

- **Numbers**: the exact figure, unit and period from the source. Round only in the direction that understates. A single customer's result is attributed to that customer, never generalised to "customers".
- **Averages and medians**: say which, and the base ("median across <n> customers who <condition>").
- **Superlatives and firsts** ("best", "only", "#1", "fastest", "first"): need independent, current proof (a ranking with its date, a test with its method). Otherwise rewrite to a specific, provable statement.
- **Comparisons with named competitors**: dated evidence, the same basis on both sides (same plan tier, same date), and a review every 90 days.
- **"Up to" claims**: show what most customers get as well, or don't use them.
- **Testimonials and quotes**: verbatim, with permission; edits for length need the customer's approval; paid or incentivised endorsements are disclosed where the law requires.
- **Certifications**: name the standard and scope exactly ("<certification> for <scope>"); "compliant" and "certified" are different claims.
- **Regulated claims** (health, finance, environmental, security guarantees): the named legal or compliance owner signs off; the register records that sign-off, it doesn't replace it.

## The approved view (artifact)

Group approved entries by topic. For each: the wording, the short form if any, the limits on use and the review date. End with "Do not use" (retired and expired claims with their replacements) and "Ask first" (pending entries and who to ask). Update it after every review; writers should never need the full register.
