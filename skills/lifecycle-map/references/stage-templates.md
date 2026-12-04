# Stage templates

Starting stage lists for common business models. Rename stages to the team's words, but keep one goal per stage and an entry rule in data. Event and field names are examples; use the ones that exist.

## Self-serve B2B SaaS (free plan or trial, with sales help for bigger accounts)

| Stage | Entry rule (example) | Goal | Main flow | Owner |
|---|---|---|---|---|
| Visitor | Known only by analytics | Sign up or subscribe | Site and content (not email) | Marketing |
| Subscriber | Opted in to the newsletter, no account | Sign up | Newsletter; lead-magnet nurture | Marketing |
| Lead | Form fill with company details, no account | Sign up or book a demo | Nurture by trigger | Marketing |
| Trial or free user | Account created | Reach activation | Onboarding emails, in-app guidance | Product, lifecycle |
| Activated | Activation event within the window | First payment | Trial-to-paid emails; sales for high-fit accounts | Lifecycle, sales |
| Paying customer | First successful payment | Adopt the second core feature, or add seats | Customer onboarding, adoption tips | Customer success |
| Expanding | Seats or usage growing for 2+ months | Upgrade or annual plan | Expansion emails, account review | Customer success, sales |
| At risk | Usage down 50% for 3 weeks, or payment failed, or renewal in 60 days with low usage | Back to normal use, or renewed | Health check from a person; dunning for failed payments | Customer success |
| Former customer | Cancelled or not renewed | Return | Win-back by reason, after 30+ days | Lifecycle |
| Returned | Paid again after being a former customer | Stay past 90 days | Re-onboarding | Customer success |

## Sales-led B2B

| Stage | Entry rule (example) | Goal | Main flow | Owner |
|---|---|---|---|---|
| Subscriber | Newsletter opt-in | Become a lead | Newsletter | Marketing |
| Lead | Form fill with company | Meet the qualification rule | Nurture by trigger | Marketing |
| Marketing-qualified | Fit score plus an intent action (pricing visit, demo request) | Accepted by sales within one working day | Hand-off; sales sequence | Marketing, SDR |
| Sales-qualified | Sales accepted, meeting held | Opportunity created | Sales follow-up (not marketing email) | Sales |
| Opportunity | Deal open | Closed won | Deal-stage content from the account executive | Sales |
| Customer | Closed won | Live and using it | Customer onboarding | Customer success |
| Renewal window | Renewal in 90 days | Renewed | Value review, renewal notice | Customer success |
| Former customer | Closed lost at renewal | Return | Win-back near their next budget cycle | Sales, lifecycle |

Rule: while a deal is open, marketing nurture pauses for that contact.

## B2C subscription app

| Stage | Entry rule (example) | Goal | Main flow |
|---|---|---|---|
| Installed or signed up | Account created | First session goal completed | In-app onboarding, push, email fallback |
| Activated | Core action done twice in the first week | Start a paid plan | Trial-to-paid; paywall |
| Subscriber (paying) | Active subscription | Habit: weekly use | Habit tips, progress summaries |
| At risk | No session in 14 days, or auto-renew switched off | Return to use | Re-engagement; reminder before renewal |
| Lapsed | Subscription ended | Resubscribe | Win-back by reason |

App-store subscriptions: the store handles billing retries and its own notices; send customers to the store's settings and don't state dates you don't control.

## Ecommerce and repeat purchase

| Stage | Entry rule (example) | Goal | Main flow |
|---|---|---|---|
| Subscriber | Opted in, no order | First order | Welcome series |
| Browser or cart abandoner | Viewed product or started checkout, no order in 4 hours | Complete the order | Browse and cart recovery |
| First-time buyer | One order | Second order | Post-purchase series, cross-sell |
| Repeat buyer | Two or more orders | Keep buying at their rhythm | Replenishment, new arrivals, loyalty |
| Lapsing | No order for 2× their usual gap | Order again | Win-back |
| Lapsed | No order for 3× their usual gap | Order or be sunset from marketing | Last win-back, then sunset |

## Precedence when flows overlap (all models)

1. Account and security emails (always sent, no promotion).
2. Billing and failed-payment emails (always sent, no promotion).
3. Onboarding and trial flows.
4. Sales sequences and person-sent emails.
5. Nurture and win-back.
6. Newsletter.
7. Promotions and announcements.

A lower flow waits or skips while a higher one is sending to the same person in the same week. Only one of onboarding, trial, nurture or win-back runs per person at a time.
