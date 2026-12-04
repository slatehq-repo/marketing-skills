---
name: signup-flow-cro
description: "Cuts drop-off between the sign-up button and the first successful login: maps every screen, field, email and wait in the flow, finds the step that loses the most people, decides keep, defer, infer or remove for each field, and fixes verification, single sign-on, password rules, card requirements and error states. Returns a flow map, a scored fix list with ship-or-test decisions and the tracking events to add. Use when someone says sign-up conversion is low, trial starts dropped, people abandon registration, asks whether to require a credit card or a work email, whether to add Google sign-in, or wants a sign-up flow review."
license: MIT
compatibility: "Any AI agent. Works from screenshots or a screen recording of each step; step-by-step funnel numbers from analytics make the diagnosis much stronger."
metadata:
  title: "Sign-up flow CRO"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, query_pages (Slate MCP); Screenshot, Web research and Pages and site analytics in the Slate app"
  homepage: "https://slatehq.com/skills/signup-flow-cro"
  author: "Slate"
  version: "1.0.0"
---

# Sign-up flow CRO

Finds and removes what stops people between clicking "Sign up" and landing in the product for the first time: extra fields, password rules, verification emails that never arrive, surprise card requests, plan pickers, CAPTCHAs and dead-end errors. The output is a map of the flow as it really is, the step that loses the most people, and a short list of fixes, each scored and marked ship or test. It treats sign-up as a means to activation, so every fix is checked against the quality of the accounts it lets through, not just the count.

## When to use

- "Our sign-up conversion is low", "people start registering and don't finish", "trial starts dropped", "should we require a credit card", "should we require a work email", "add Google sign-in?", "review our sign-up flow", "verification emails aren't being clicked".
- Self-serve trials, freemium accounts, waitlists, app account creation, and ecommerce account creation at checkout.
- Not for what happens after the first login: use `onboarding-activation-cro`. Not for lead, demo or contact forms that don't create an account: use `form-cro`. Not for the page before the sign-up button: use `page-cro-audit`.

## What you need

Required:
- **The flow**: the sign-up URL plus screenshots or a recording of every step, including the verification email, error messages and the first screen after login. Ask the user to record it, or to give you a test account to walk it with; don't create accounts yourself unless the user explicitly asks.
- **The model**: free trial, freemium, card-required trial, paid sign-up, waitlist, or sales-assisted.

Ask for, or assume and state:
- **Step numbers for the last 28 days**: sign-up page views, form starts, submits, verified, first login. Split by device and by traffic source if possible. Without them, rank by friction and say so.
- **Why each field exists**: who uses it and when (sales routing, fraud checks, personalisation, billing).
- **Constraints**: compliance (age, consent, KYC), fraud or spam problems, sales-qualification rules.
- **Quality numbers**: activation rate and trial-to-paid rate, so fixes don't trade quality for volume.

## Data and tools

- **In Slate:** Screenshot captures the public sign-up page as a desktop visitor sees it. Web research reads the page and competitors' sign-up pages for comparison. Pages and site analytics give GA4 sessions and key events (such as a `sign_up` event) per page, scoped by channel. Steps behind the form (verification, first login) are signed-in or in an inbox, so they need the user's screenshots.
- **With the Slate MCP server:** `screenshot_page` with `screenshot_type: "fullPage"` and `"aboveTheFold"`; `web_research` with `action: "scrape"` for the page copy; `query_pages` with `view: "list"`, `search` set to the sign-up path and `filters.channel_group` to compare channels.
- **Without Slate:** the user's screenshots or screen recording, and step counts from GA4, the product analytics tool or the authentication provider's logs.

## Procedure

1. **Map the flow as it is.** One row per screen or wait: what the user sees, fields (required or optional), actions, any trip to the inbox, and where they land next. Count screens, required fields, clicks, inbox trips and the time it takes on a phone. Write the count at the top; it is the baseline.
2. **Find the leak.** With numbers, compute conversion between each step and find the largest drop in absolute users. Compare devices: a phone completion rate much lower than desktop points at layout, keyboards or password managers. Compare sources: paid visitors dropping at the first field usually means the ad oversold. Without numbers, rank steps by friction: inbox trips, required fields, surprises.
3. **Judge every field.** For each one ask: does the product or a person need it before the first login? Decide one of four:
   - **Keep**: needed now (email, a password or passwordless link, consent where law requires it).
   - **Defer**: ask in onboarding, when it changes what the user sees (role, team size, use case).
   - **Infer**: get it another way (company from the email domain or an enrichment tool, country from the browser).
   - **Remove**: nobody uses it.
   "Sales would like it" is a reason to defer, not to keep.
4. **Check the mechanics.** Single sign-on that matches the audience (Google and Microsoft for B2B, Apple and Google for consumer apps); one email field, never "confirm email"; password rules shown before typing, paste allowed, a show-password toggle, or a magic link instead; correct input types and autofill attributes so phones show the right keyboard and password managers work; inline errors that say how to fix the problem; "email already registered" with a log-in link, not a dead end; no visible CAPTCHA unless abuse forces one.
5. **Check the commitments.** Card required: it usually cuts sign-ups and raises the share who pay; decide on trial-to-paid revenue per visitor, not sign-up count, and test it if traffic allows. Work email only: blocks free-mail users who may be real buyers; prefer accepting any email and qualifying later unless abuse or sales capacity forces it. Plan selection before the account exists: move it after, unless the price decides the setup.
6. **Check verification and the email.** Let people into the product before verifying, with a grace period, unless fraud or compliance rules it out. If verification stays: a subject line that says what to do, a recognisable sender, one button, a resend link on the waiting screen, and a way to fix a mistyped address. Check it lands in the inbox, not spam, with the main free-mail providers.
7. **Check expectations and the handoff.** Before the form: trial length, "no card needed" if true, how long sign-up takes, a privacy line. After submit: the user lands somewhere useful, not an empty dashboard; that first screen belongs to `onboarding-activation-cro`.
8. **Score and decide.** Score each fix on impact, confidence and effort (1–5, effort 5 = least work) and multiply. Ship defects and clear friction cuts. Test changes that can shift account quality (card requirement, work-email rule, removing verification, single sign-on only) with activation rate and trial-to-paid as guardrails; hand them to `ab-test-designer`.
9. **List the tracking gaps.** You can't fix what you can't see. Recommend events for each step: sign-up page view, form start, submit, error (with field), verification sent, verified, first login.

## Output

```markdown
## Sign-up flow review: <product>, <date>
Model: <trial / freemium / card-required / waitlist>. Data: <source, window> or "no step numbers".
Baseline: <n> screens, <n> required fields, <n> inbox trips, <time> on a phone.

### Flow map
| Step | Screen | Fields (required) | Action | Users in | Users out | Step conversion |

### Biggest leak
<step, numbers, and the likely cause with evidence>

### Field decisions
| Field | Used by / when | Decision (keep / defer / infer / remove) | Where it moves |

### Fixes
| # | Fix | Evidence | I | C | E | Score | Ship or test | Guardrail |

### Proposed flow
<the new step list, with the counts compared with the baseline>

### Tracking to add
- <event>: <when it fires>
```

## Quality checks

- Every step in the map comes from a screenshot or recording, not from memory of how the flow "should" work.
- Each field has a named user and moment, or a decision to defer, infer or remove.
- The phone flow was checked, including keyboards and password-manager autofill.
- Changes that affect account quality carry a guardrail (activation or trial-to-paid) and are tested or watched, not assumed.
- No benchmark from another company is used as the target; the target is this flow's own baseline.
- The verification email was looked at, not just the form.

## Common mistakes

- **Counting sign-ups, not activated accounts.** Removing every barrier can fill the funnel with accounts that never use the product. Judge on activated accounts per visitor.
- **Asking onboarding questions at sign-up.** Role, team size and goals belong after the account exists, when the answer can change the first screen.
- **Blocking free-mail addresses by reflex.** Many small-business and founder buyers use them.
- **Hiding the card requirement until the last step.** If a card is required, say so before the form; surprises cause the worst drop.
- **Ignoring the inbox.** A verification email in spam is a broken flow that analytics shows as "user didn't verify".
- **Fixing desktop only.** Phone keyboards, autofill and small tap targets are where many flows fail.

## Related skills

- `onboarding-activation-cro`: the steps from first login to first value.
- `form-cro`: lead and demo forms that don't create an account.
- `ux-microcopy`: error messages, labels and the waiting screen copy.
- `ab-test-designer`: plan the card-required or verification test with guardrails.
- `tracking-plan`: define the step events properly in analytics.
- `onboarding-emails`: the verification and welcome emails as part of a sequence.
