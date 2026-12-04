# Metrics, denominators and joins

## Inbox metrics

| Metric | Formula | Notes |
|---|---|---|
| Delivered | Sent − hard bounces − soft bounces | The denominator for every rate below |
| Unique click rate | Unique clickers ÷ delivered | The main inbox metric. Exclude clicks the platform marks as bots or scanners, where it does |
| Unsubscribe rate | Unsubscribes ÷ delivered | Above 0.5% on one send: check audience, frequency and the promise made at signup |
| Spam report rate | Spam reports ÷ delivered | Platform-reported complaints undercount Gmail, which doesn't report individual complaints; Gmail's own rate is in Postmaster Tools. At 0.1%: act; 0.3% is Gmail's ceiling |
| Hard bounce rate | Hard bounces ÷ sent | At 2% or more on a send: check the list source |
| Disaffection ratio | (Unsubscribes + spam reports) ÷ unique clicks | Above 1 means the send lost more people than it engaged |
| Open rate | Opens ÷ delivered | Inflated by Apple Mail Privacy Protection and some security tools, deflated where images are blocked. Show it, label it, never rank on it |

Click-to-open rate inherits the open problem; leave it out.

## Site metrics (GA4)

| Metric | Source | Notes |
|---|---|---|
| Email sessions | GA4 default channel group "Email", or the source/medium your links carry | Untagged links and clients that strip tags land in Direct |
| Key events from email | Same filter, by key event name | Use the events that mean a lead or signup |
| Key events per 1,000 delivered | Key events ÷ delivered × 1,000 | Joins the inbox and site layers; the fairest way to rank campaigns of different sizes |

GA4 credits sessions, HubSpot credits contacts; the two numbers won't match, and shouldn't be forced to.

## CRM views (HubSpot)

| View | Rule | What it's good for | Weakness |
|---|---|---|---|
| Sourced by email | Contact's original source is email marketing | Strict, simple, no double-counting | Undercounts: most contacts existed before they got email |
| Last touch by email | Contact's latest source is email marketing | Shows email bringing people back to convert | Misses influence earlier in the journey |
| Influenced | Deal created within 30 days after someone at the company clicked a campaign (needs the recipient-level click export) | Closest to how B2B buying works | Correlation, not cause; overlaps with other channels' influence |

Never sum the views. Present them side by side, and say which one the headline uses.

### Joining the click export to deals

1. From the recipient-level export, take contacts with a click in the period, with email address and click date. Drop clicks marked as bots.
2. Match each email address to a synced HubSpot contact, then to its company.
3. Take deals at those companies created within 30 days after the first click (choose the window with the user; 30 days suits a short cycle, 60–90 a long one).
4. Count deals and sum amounts per campaign. A deal touched by two campaigns counts once in the total and is listed under both, marked shared.
5. Report how many clickers couldn't be matched to a contact or company.

## Diagnosis table

| Pattern against the comparison period | Likely cause | Next step |
|---|---|---|
| Clicks down, bounces or spam reports up | Delivery or list problem | `email-deliverability-audit` |
| Opens down at one mailbox provider, clicks flat | A measurement change at that provider | Note it; re-baseline on clicks |
| Clicks flat, email sessions down | Tagging broke, or links point to pages that redirect and drop tags | Check a link from each campaign |
| Sessions flat, key events down | Landing page or offer problem | `page-cro-audit` on the top landing page |
| Key events flat, fewer deals | Lead quality or sales follow-up | Check lifecycle stage moves and time to first sales touch |
| Unsubscribes up across all sends | Frequency or audience drift | Review cadence per segment; sunset non-clickers |
| Unsubscribes up after one send | That email's audience or promise | Compare the segment with the signup promise |
| One flow with zero key events for 60+ days | Broken trigger, stale content or dead links | Open the flow, check entries and links |

## Sample sizes

Rates from fewer than about 500 delivered, or fewer than about 20 clicks, move a lot by chance. Mark them "too small to compare" rather than ranking them. For comparisons between two versions of an email, use `ab-test-designer` before the send, not after.
