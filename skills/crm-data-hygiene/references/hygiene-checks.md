# Hygiene checks

Run every check that the available fields allow, and list the ones you couldn't run with the field that was missing. Thresholds are defaults; replace them with the team's own (for example a 24-month stale rule for long enterprise cycles).

Severity: **high** breaks routing, reporting or sending, or costs money; **medium** degrades segments and scoring; **low** is cosmetic.

## Duplicates

| Object | Rule | Confidence | Severity | Notes |
|---|---|---|---|---|
| Contacts | Same normalised email | Certain | High | Most CRMs block this on create but not always on import or integration sync. |
| Contacts | Same first and last name and same company domain, different emails | Likely | Medium | Often an old and a new address; check activity dates. |
| Contacts | Same email local part at two domains of the same company (`jo@acme.com`, `jo@acme.co.uk`) | Possible | Low | Person check only. |
| Companies | Same normalised domain | Certain | High | Splits contacts and deals across records. |
| Companies | Same normalised name, different or missing domain | Likely | Medium | Subsidiaries and regional entities can be legitimate: check before merging. |
| Deals | Same company, same or near-same name, overlapping open dates | Likely | High | Double-counts pipeline. Often a deal created by two reps or by an integration. |

Never treat free-mail domains (gmail.com, outlook.com, yahoo.com and similar) as company domains when matching.

## Completeness

| Object | Field | Flag when | Severity | Fix route |
|---|---|---|---|---|
| Contacts | Email | Empty | High (can't be emailed or matched) | Owner or enrichment; else suppress |
| Contacts | Lifecycle stage | Empty | High (reports and routing skip it) | Rule from deals and activity; else "lead" by agreed default |
| Contacts | Company link | No associated company | Medium | Link by business email domain |
| Contacts | Original source | Empty or "offline" for form-created contacts | Medium | Usually a capture problem; see `tracking-plan` |
| Contacts | Owner | Empty on leads past the routing stage | High | Routing rules |
| Companies | Domain | Empty | High (breaks matching) | From associated contacts' business emails |
| Companies | Industry, size, country | Empty where segments or scoring use them | Medium | `lead-enrichment` |
| Deals | Amount | Empty or 0 on open deals past the first stage | High | Deal owner |
| Deals | Close date | Empty | High | Deal owner |
| Deals | Contacts | No associated contact | High (attribution impossible) | Deal owner |
| Deals | Company | No associated company | High | From the deal's contacts |
| Deals | Source | Empty | Medium | From the first contact's original source, if the team agrees |

## Validity

| Check | Flag when | Severity |
|---|---|---|
| Email format | Not a valid address, spaces, two @ signs | High |
| Role addresses | `info@`, `sales@`, `support@`, `noreply@` as a person's contact | Medium |
| Hard bounces and unsubscribes | Still on marketing lists or marked as marketing contacts | High |
| Test and junk | Names like "test", "asdf", your own domain on non-employee records, obvious spam | Medium |
| Internal staff | Employees' records counted as leads | Medium |
| Picklist drift | Country, state, industry values outside the agreed list ("USA", "U.S.", "United States") | Medium |
| Amounts | Negative, or in the wrong currency for the pipeline | High |

## Consistency

| Check | Flag when | Severity |
|---|---|---|
| Customer without a win | Lifecycle "customer" with no closed-won deal on the contact or company | Medium |
| Win without a customer | Closed-won deal whose contacts aren't "customer" | High (customer counts and suppression wrong) |
| Open deal in the past | Open deal with close date before today | High (forecast wrong) |
| Stage regression | Lifecycle stage moved backwards without a recorded reason | Low |
| Stuck deals | In the same stage for more than twice the median time for that stage | Medium |
| Pipeline mismatch | Deal stage that doesn't belong to its pipeline | High |
| Company split | Contacts on one domain linked to two or more company records | High |

## Staleness

| Check | Default rule | Action |
|---|---|---|
| No activity | No activity in 12 months, no open deal, not a customer | Review, then suppress or set as non-marketing |
| Never engaged | Created more than 6 months ago, no email engagement, no form submission since | Suppress from regular sends |
| Old open deals | Open, no activity in 90 days | Ask owner to update or close |
| Departed owner | Records owned by someone who left | Reassign by rule |

Engagement signals from email opens are unreliable (privacy features load images automatically); use clicks, replies, form submissions and meetings instead.

## Merge survivorship

1. Keep the record with an open or won deal. If both have one, keep the older record and flag for a person.
2. Otherwise keep the record with the most activity in the last 12 months.
3. Otherwise keep the oldest record (it carries the original source).

Field by field:
- Contact details (email, phone): most recently updated non-empty value; keep the other email as a secondary address if the CRM allows.
- Original source and create date: from the oldest record.
- Lifecycle stage: the most advanced stage.
- Owner: the owner of the survivor; flag disagreements.
- Never overwrite a non-empty value with an empty one.

Merge in batches (50 groups at most), check a sample of merged records after each batch, and keep the merge list with dates as the record of what was done.

## Import file shape

One row per record and field change, or one row per record with only the changed columns:

```text
Record ID, <field 1>, <field 2>, ...
<id>, <new value>, <new value>
```

Include the record ID column so the import updates existing records. Leave unchanged fields out of the file rather than blank: some importers overwrite with blanks. Test with five rows before importing the rest.
