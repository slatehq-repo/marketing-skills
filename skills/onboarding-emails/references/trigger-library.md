# Onboarding trigger library

Common onboarding moments, the trigger that catches each, and what the email should do. Waits are starting points: replace them with the median time users take to reach the step plus a margin, once you have the data. Every email re-checks its condition at send time.

## Account and setup

| Moment | Trigger | Email's one job | Notes |
|---|---|---|---|
| Signed up, email not verified | No verification 1 hour after signup; again at 24 hours | Verify in one click | Account email: no promotion, no tips. Stop after two. |
| Verified, first setup step not started | No `setup_started` 24 hours after verification | Start step 1, with how long it takes | Deep link to the step. Offer a reply for help. |
| Setup step failed | Error event (integration failed, import rejected) | Fix the specific error | Plain text from support. Name the error and the fix; a generic "need help?" doesn't count. |
| Setup started, not finished | Step 1 started, not completed after 24 hours | Finish the step | Say where they stopped and what's left. |
| Setup finished, no first result | No `first_value` event 48 hours after setup | Get the first result | Use a template or sample data if the product has one. |

## First value and habit

| Moment | Trigger | Email's one job | Notes |
|---|---|---|---|
| First value reached | `first_value` event | Confirm briefly and show the next step | Skip if the product already celebrates it on screen. |
| No second session | No return within 3 days of first value | Show one use case that brings them back weekly | Tie it to their signup goal if collected. |
| Second use reached | Second `first_value`-type event within 7 days | Nothing, or one tip for a feature retained users adopt | Don't email for the sake of it. |
| Week 2 summary | 7–10 days after signup, only if activity data exists | What they've done so far, and the one thing worth doing next | Real numbers from their account only. |

## Teams

| Moment | Trigger | Email's one job | Notes |
|---|---|---|---|
| Admin hasn't invited anyone | Activated, no invite sent after 3 days (team products only) | Invite one teammate, with a reason tied to the work | Never before the admin has seen value. |
| Invitation not accepted | Invite pending 3 days | To the admin: resend or share the link another way | One reminder to the invitee is enough; the rest go to the admin. |
| Invited user joined | `invite_accepted` | Welcome to the team's workspace: who invited them, what the team uses it for, their first action | Separate track from the admin's. |
| Invited user idle | Joined, no action in 3 days | One first action, specific to their role | Leave the admin out of it; this one is between the product and the new user. |

## Quiet periods

| Moment | Trigger | Email's one job | Notes |
|---|---|---|---|
| Inactive early | No login 7 days, within the first 14 days | Pick up where they left off: name the exact step | One email; then hand over to the win-back flow. |
| Inactive after activation | No login 14 days after activation | Move to `win-back-campaign` | Onboarding stops here. |

## Variants by signup answer

If the signup form asks for role or goal, write variants only where the first step really differs. Example: an analytics product asks "What do you want to do first?" with three answers. Each answer gets its own welcome email and first stuck email; from the first-value milestone on, the tracks merge.

## Human touch for high-value signups

Trigger: signup from a company that matches the ideal customer profile (size, industry, role), checked against the CRM or enrichment data. One plain-text email from a named person within a working day: one sentence on why they're writing, one question about what the user wants to get done, an optional calendar link. If they reply, a person takes over and the automated stuck emails pause for that user.

## Push, in-app and SMS

For apps, a push notification can carry the stuck nudge for first-session steps, with email as the fallback after 24 hours. In-app messages handle guidance during a session; email handles bringing people back. SMS only with explicit SMS consent, and only for something the user asked to be texted about.
