# Worked example: guide-download nurture

An illustrative sequence for a made-up B2B company, "Acme Reports", which sells reporting software to agency owners. Names, numbers and the customer story are placeholders to show the format, not real data. Two emails are written in full; the others are shown in the overview table.

## Brief

- Trigger: downloaded "The client reporting checklist" with the box "Send me the guide and occasional emails on client reporting" ticked.
- Goal: start a free trial.
- Reader: owner or ops lead at a 5–30 person agency, writing monthly client reports by hand.
- Promise at signup: the checklist now, plus "occasional emails on client reporting".
- Sender: Priya, head of customer success. Reply-to: priya@acme-reports.example, read daily.
- Platform: HubSpot workflows. Consent basis: explicit opt-in checkbox, recorded with date and form name. Regions: US, UK, EU.

## Sequence overview

Trigger: form "Checklist download" submitted with opt-in = yes | Goal: trial started (CRM property "Trial start date" is known)
Suppressed: customers, open deals, unsubscribed, bounced, in the trial or onboarding workflow
Exit: goal met, checked before every email | Re-entry: never | Cap: one marketing email a day, three a week

| # | Sends | Job | Action asked | Skip or branch | Judged on |
|---|-------|-----|--------------|----------------|-----------|
| 1 | Within 5 minutes | Deliver the checklist | Open the checklist | none | Click rate on the checklist link |
| 2 | Day 2, 9:00 local | Quick win: the three items most reports miss | Apply one item this week | none | Clicks; replies |
| 3 | Day 5, 9:00 local | Why manual reports break at 10+ clients | Read the post on report templates | Clicked pricing in email 2 → go to email 5 | Clicks |
| 4 | Day 9, 9:00 local | Customer story | Read the story | none | Clicks to the story |
| 5 | Day 14, 9:00 local | Direct ask with the setup offer | Start the trial | none | Trials started within 7 days |

## Email 1: deliver the checklist

Sends: within 5 minutes of the trigger | Only if: opt-in = yes | Exit if: trial started

Subject A / preview A: "Your client reporting checklist" / "14 checks, one page, and the two most teams skip"
Subject B / preview B: "Here's the checklist you asked for" / "Print it, or keep the Google Doc version"

Body:

> Hi {first name | there},
>
> Here's the checklist: [Download the checklist]
>
> It has 14 checks we run on every client report before it goes out. If you only have five minutes, start with checks 3 and 9. They catch the two mistakes clients notice first: a date range that doesn't match the invoice, and a chart without a "compared to what".
>
> Over the next two weeks I'll send four short emails on getting reports out faster. If you'd rather not get them, the unsubscribe link is at the bottom.
>
> Priya
> Head of Customer Success, Acme Reports

Button: "Download the checklist" → `https://acme-reports.example/checklist?utm_source=hubspot&utm_medium=email&utm_campaign=checklist-nurture&utm_content=email-1`

Plain text:

```
Hi {first name | there},

Here's the checklist:
https://acme-reports.example/checklist?utm_source=hubspot&utm_medium=email&utm_campaign=checklist-nurture&utm_content=email-1

It has 14 checks we run on every client report before it goes out. If you only have five minutes, start with checks 3 and 9. They catch the two mistakes clients notice first: a date range that doesn't match the invoice, and a chart without a "compared to what".

Over the next two weeks I'll send four short emails on getting reports out faster. If you'd rather not get them, the unsubscribe link is below.

Priya
Head of Customer Success, Acme Reports

You're getting this because you downloaded the client reporting checklist at acme-reports.example.
Acme Reports, <street address>, <city>, <postcode>, <country>
Unsubscribe: {unsubscribe link}
```

Judged on: click rate on the checklist link (baseline: none yet; set it after the first 200 sends).

## Email 4: customer story

Sends: day 9, 9:00 local | Only if: no trial started | Exit if: trial started

Subject A / preview A: "How <agency name> cut reporting day to an afternoon" / "<number> clients, one template, and what they stopped doing"
Subject B / preview B: "What changed when <agency name> stopped copying charts" / "A short story from an agency your size"

Body:

> Hi {first name | there},
>
> <Agency name> runs reports for <number> clients. Until last spring, reporting day took <owner name> and one analyst most of the first working day of the month.
>
> They changed one thing first: one template per service line instead of one per client. Then they connected the data sources once, so the numbers fill in by themselves. Reporting day now takes <time, as approved by the customer>.
>
> The part they didn't expect: clients started reading the reports, because each one now opens with three sentences on what changed and why.
>
> The full story, with their template: [Read how they did it]
>
> Priya

Button: "Read how they did it" → `https://acme-reports.example/customers/<agency>?utm_source=hubspot&utm_medium=email&utm_campaign=checklist-nurture&utm_content=email-4`

Plain text: the same words, the link written out, and the same footer as email 1.

Open items:
- [placeholder] agency name, client count, time saved and the owner's name: from the published case study, with the customer's written approval.

Judged on: clicks to the story; trials started within 7 days by people who clicked.

## Measurement plan

- Per email: click rate on delivered, unsubscribe rate, complaint rate (from the platform), replies (from the inbox).
- Sequence: share of entrants who start a trial within 30 days of entering, compared with a 10% holdout that gets only email 1.
- Review after 500 entrants. Rewrite any email with unsubscribes above 0.5%; pause the sequence if complaints pass 0.1%.
