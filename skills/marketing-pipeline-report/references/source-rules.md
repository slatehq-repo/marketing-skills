# Source rules for the pipeline report

Show these rules to the user before computing anything, adapted to their CRM, and put the final version in the report's "Rules used" section.

## Period basis

| View | Which deals | Value |
|---|---|---|
| Pipeline created | Deals created in the period, in the agreed pipelines | Current amount at the pull date (state it) |
| Revenue won | Deals closed-won with a close date in the period | Amount at close |
| Win rate | Deals closed (won or lost) in the period | Won ÷ (won + lost), by count; by value only if asked |
| Days to close | Deals won in the period | Median of close date minus create date |

If the deal create date isn't available, use the date the deal entered its first stage and say so in the rules.

## Default source mapping (HubSpot)

HubSpot's "original source" is the first-touch source; "latest source" is the last-touch source. Map each value, then let the user change it.

| CRM source | Default group | Notes |
|---|---|---|
| Organic search | Marketing | Split branded and non-branded only if the source detail allows it |
| Paid search | Marketing | |
| Paid social | Marketing | |
| Organic social | Marketing | Founder and employee posts land here too |
| Email marketing | Marketing | Includes newsletters and nurture sends |
| Referrals | Marketing | Links from other sites; check the detail for partner sites |
| Other campaigns | Marketing | Usually tagged links that matched no other source |
| AI referrals (if your CRM records it) | Marketing | Visits from AI assistants |
| Direct traffic | Unknown (web) | Untagged visits, typed URLs, lost referrers. Report apart; never fold into marketing silently |
| Offline sources: list import | Depends on the list | Event, webinar or content-download lists: marketing. Purchased or sales prospecting lists: sales |
| Offline sources: created by a rep, browser extension, sales tool | Sales | |
| Offline sources: integration | Depends on the tool | Form, webinar and chat tools: marketing. Sales engagement tools: sales |
| Partner or affiliate fields | Partner | Only when the CRM records them consistently |
| Blank | Unknown | Count and show |

For Salesforce or other CRMs, map "lead source" and campaign member first-response dates the same way: one group per value, agreed with sales.

## Sourced

- One source per deal.
- Use the contact on the deal created first. If it was created before the deal, the deal takes that contact's original source group.
- If every contact was created after the deal, the deal is sales-sourced, unless the user's rules say a contact created within an agreed window (for example 7 days) still counts.
- A deal with no contacts is unknown.

## Influenced

- A deal is marketing-influenced when any contact on it has a marketing original source or a marketing latest source.
- Influenced includes sourced. Report "influenced, not sourced" as its own line if the user wants the difference.
- What this view can't see: marketing touches the sync doesn't carry (form submissions, email clicks, event attendance, ad clicks per contact) and their dates. For a strict definition, "a marketing touch between deal creation and close", export those touches with dates from the CRM.

## Campaign level

- Read the campaign from UTM fields when the contact record has them, else from the UTM parameters on the first page URL, else from the source detail.
- A strong setup keeps two sets per visitor, with consent: the first UTM set ever seen and the latest one, plus click IDs and the outside referrer, and writes both into the contact at signup or form fill. Then first-touch and last-touch campaigns can be read per contact. If the user doesn't have this, point to `utm-governance` and `tracking-plan`.

## Thresholds

| Rule | Threshold |
|---|---|
| Unattributed share in the headline | More than 20% of pipeline created |
| Small sample, counts only | Fewer than 5 deals in a row |
| Campaign table allowed | Campaign field filled for at least half the contacts in scope |
| Currency | Convert at one stated rate per period, or report per currency |
