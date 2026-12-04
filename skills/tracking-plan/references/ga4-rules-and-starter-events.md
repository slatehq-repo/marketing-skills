# GA4 rules and starter events

Read this while naming events and parameters (step 3 and 4 of the procedure). Limits are for a standard GA4 property; GA4 360 allows more. Google changes limits from time to time: if a number matters for a decision, check Google's current documentation.

## Names and limits

| Rule | Limit |
|---|---|
| Event name length | 40 characters |
| Event name characters | Letters, numbers and underscores; must start with a letter |
| Case | Names and values are case-sensitive: `Sign_Up` and `sign_up` are different events |
| Reserved prefixes | `google_`, `ga_`, `firebase_` (for event names and parameter names) |
| Reserved event names | Includes `session_start`, `first_visit`, `user_engagement`, `first_open` and other automatically collected names: don't send your own events with these names |
| Parameters per event | 25 |
| Parameter name length | 40 characters |
| Parameter value length | 100 characters (longer values are cut) |
| Custom dimensions | 50 event-scoped, 25 user-scoped |
| Custom metrics | 50 |
| Key events | 30 per property |
| User property name | 24 characters |

Two things that catch teams out:
- **Registration is not retroactive.** A parameter sent for months but registered as a custom dimension today shows values only from today.
- **Cardinality.** When a dimension has too many distinct values for a day, reports group the rest into "(other)". Keep IDs, timestamps, free text and full URLs out of registered dimensions. If you need them, use BigQuery export.

## Recommended events to reuse

GA4 fills some of its reports from these names, so use them when the meaning fits:

| Situation | Recommended event | Useful parameters |
|---|---|---|
| Account created | `sign_up` | `method` |
| Logged in | `login` | `method` |
| Lead form submitted (demo, contact, download) | `generate_lead` | `lead_source`, `form_name`, `value`, `currency` |
| Checkout started | `begin_checkout` | `value`, `currency`, `items` |
| Order completed | `purchase` | `transaction_id`, `value`, `currency`, `items` |
| Search on site | `search` | `search_term` |
| Content shared | `share` | `method`, `content_type`, `item_id` |

`transaction_id` on `purchase` lets GA4 drop duplicate purchases with the same ID.

## Starter set: B2B SaaS (example)

Adjust to the product; this is a starting point, not a standard.

| Event | Trigger | Key event? |
|---|---|---|
| `generate_lead` (`form_name: demo`) | Demo form accepted by the server | Yes, once per session |
| `sign_up` | Account created (server confirmed) | Yes, once per session |
| `trial_started` | Trial begins (if separate from signup) | Optional |
| `onboarding_step_completed` (`step_name`, `step_number`) | Each onboarding step done | No |
| `activation_reached` (`activation_rule`) | The product's activation rule met (e.g. first project shared) | Often yes |
| `invite_sent` (`invite_count`) | Teammate invited | No |
| `plan_upgraded` (`plan`, `value`, `currency`) | Paid plan started or upgraded | Yes |
| `pricing_viewed` | Pricing page or modal viewed | No |

User properties: `account_id`, `plan`, `role`, `company_size_band`. User ID: your internal user ID after signup or login.

## Starter set: ecommerce (example)

| Event | Trigger | Key event? |
|---|---|---|
| `view_item` | Product page viewed | No |
| `add_to_cart` | Item added | No |
| `begin_checkout` | Checkout opened | No |
| `add_shipping_info`, `add_payment_info` | Checkout steps done | No |
| `purchase` | Order confirmed (with `transaction_id`) | Yes, every event |
| `sign_up` | Account created | Optional |

## Test record per event

For each event, write down before release:
- The steps to trigger it (page, action, test account).
- What must appear in DebugView or the tag preview: event name, each parameter and an example value.
- What must not happen: firing twice, firing on page load, firing on a failed submit.
- The reconciliation: GA4 count against the backend for the same 7 days, and the gap you expect (the share of visitors who decline consent or block scripts).
- The date it passed and who checked it.
