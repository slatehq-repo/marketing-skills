# Medium to GA4 channel

Use this table to build the allowed-values list (step 2–5 of the procedure). It summarises how GA4's default channel group sorts sessions, by session source and medium. Google publishes the full rules and the lists of search, social, video and shopping sites in its "Default channel group" help page; check it when a value isn't covered here, because Google updates the rules.

## How GA4 decides (simplified)

- **Paid** means the medium matches `cpc`, `ppc`, `retargeting`, anything containing `cp`, or anything starting with `paid`. The source then decides which paid channel: a search engine gives Paid Search, a social site Paid Social, a video site Paid Video, a shopping site or a campaign name containing "shop" or "shopping" Paid Shopping. Any other source gives **Paid Other**.
- **Unpaid** channels match the medium (or the source) exactly, as in the table below.
- Anything that matches nothing lands in **Unassigned**.
- Whatever channel GA4 picks, its reports show `Email` and `email` as separate source or medium rows, so keep everything lowercase.

## Recommended values

| Situation | utm_source | utm_medium | GA4 channel |
|---|---|---|---|
| Google Ads (auto-tagged) | (set by gclid) | (set by gclid) | Paid Search |
| Microsoft Ads | `bing` | `cpc` | Paid Search |
| LinkedIn Ads | `linkedin` | `paid-social` | Paid Social |
| Facebook / Instagram ads | `facebook` / `instagram` | `paid-social` | Paid Social |
| YouTube ads (manual tags) | `youtube` | `paid-video` | Paid Video |
| Display banners | network name | `display` | Display |
| Own newsletter or nurture email | list or program name | `email` | Email |
| Sponsored placement in someone else's newsletter | newsletter name | `email` or `paid-sponsorship` (pick one, write it down) | Email or Paid Other |
| Organic social post | `linkedin`, `facebook`, `instagram`, `reddit`, `youtube` | `social` | Organic Social |
| Affiliate paid per result | partner name | `affiliate` | Affiliates |
| Unpaid partner or directory link | partner name | `referral` | Referral |
| SMS | `sms` or provider | `sms` | SMS |
| App push notification | app name | `push` | Mobile Push Notifications |
| Podcast, webinar, event, QR code, print | show / event name | needs a custom channel group (for example `podcast`, `event`, `qr`) | Unassigned without one |
| Link on your own site or app | never tag | never tag | (keeps the real source) |

## Values that cause trouble

| Value | Where GA4 puts it | Use instead |
|---|---|---|
| `utm_medium=organic` | Organic Search | `social`, `email` or `referral` |
| `utm_medium=newsletter` | Unassigned | `email` |
| `utm_medium=social-paid`, `sponsored`, `influencer` | Unassigned | `paid-social`, or a custom channel group |
| `utm_medium=Email` (capital) | Same channel, but a separate row in reports | `email` |
| `utm_source=email` with medium `newsletter` | Email (by source), with a useless source | source = list name, medium = `email` |

## Custom channel groups

When a team runs channels GA4 has no default for (podcasts, events, partner marketplaces, AI assistants as referrers), add a custom channel group in GA4 Admin with rules on the mediums and sources in your allowed list, and keep the default group untouched for comparison. For AI assistants, a rule on referrer sources such as `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com` and `claude.ai` gives a floor, not a total: many assistant visits arrive with no referrer and show as Direct.

## Register columns (copy into the sheet)

| Column | Example (illustrative) |
|---|---|
| Created | 2 June |
| Owner | name |
| Destination URL | `https://example.com/pricing` |
| utm_source | `linkedin` |
| utm_medium | `paid-social` |
| utm_campaign | `yyyymm_launch_reporting-feature_us` |
| utm_content | `video-a` |
| utm_term | (empty) |
| Final URL | assembled from the row |
| Short link | if used |
| Expected channel | Paid Social |
| Checked | date and who |
