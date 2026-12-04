# Microcopy patterns by component

One pattern per job. Use the pattern, then adjust to the voice. All examples are illustrative.

## Onboarding

- **Welcome**: one line on what they can do first, not a tour of everything. "Let's send your first invoice. It takes about two minutes."
- **Steps**: one action per screen; the heading is the action ("Connect your bank"), the body says why it helps now ("So payments are matched to invoices automatically").
- **Checklists**: 3-5 items, each a verb + object, in the order that reaches the first result fastest. Show progress ("2 of 4 done"). Let people skip optional steps and say they can come back.
- **Skippable steps**: "Skip for now" (not "Skip"), and say where to find it later.
- **First result**: name what they just achieved and the next most useful step. "Invoice sent. Want reminders to go out automatically if it isn't paid in 14 days?"

## Empty states

Four kinds; each needs different copy.

| Kind | Pattern | Example |
|---|---|---|
| First use | What will appear here + how to start | "Your reports will appear here. Create one from a template to start." |
| No results | Nothing matched + how to widen the search | "No contacts match these filters. Clear a filter or search by email." |
| All done | Confirm the good news + optional next step | "Inbox zero. New replies will show up here." |
| Error or no access | What's wrong + how to fix or who to ask | "You don't have access to this folder. Ask an admin to add you." |

One primary action per empty state. Illustrations are optional; the words carry the meaning.

## Errors

Pattern: **what happened + what to do**. Add why only when it helps the user fix it.

| Type | Pattern | Example |
|---|---|---|
| Field validation | State the rule as an instruction, next to the field | "Use at least 12 characters." |
| Format | Show an example of the right format | "Enter a VAT number like GB123456789." |
| Payment | Say what failed and the two most likely fixes | "Your card was declined. Try another card, or contact your bank." |
| Permission | Say who can grant access | "Only workspace admins can change billing. Ask <admin name> to update it." |
| Not found | Say what's missing and offer a way back | "This page was moved or deleted. Go to your dashboard." |
| System failure | Own it, say what's saved, say what to do | "We couldn't save your changes. Your draft is kept on this device; try again in a minute." |
| Rate or plan limit | State the limit and the options | "You've used all 5 projects on the Free plan. Archive one or upgrade to add more." |

Rules: keep what the user typed; validate when they leave the field, not on every keystroke; put the message next to the field and tie it to the field for screen readers; never show a raw code without a human sentence.

## Confirmations

- **Title** asks about the specific action and object: "Delete 3 files?"
- **Body** states the consequence: who loses what, and whether it can be undone.
- **Buttons**: the confirming button repeats the verb ("Delete files"); the other is "Cancel".
- For high-risk actions (deleting a workspace), ask the user to type the name. Don't use this for low-risk actions; it trains people to ignore friction.
- Prefer undo over confirmation for reversible actions: "Message archived. Undo".

## Success and toasts

- Past tense, short, specific: "Invoice sent to Acme." Not "Success!"
- Add one next step only when it's useful now.
- Don't use a toast for something the user must read later; it disappears.

## Loading and progress

- Under a second: no text.
- A few seconds: say what's happening ("Checking availability…").
- Long tasks: say what, how long, and whether they can leave ("Importing 2,400 contacts, about a minute. We'll email you when it's done.").

## Tooltips and helper text

- Only for things that aren't obvious. If every field needs a tooltip, the labels are wrong.
- Answer the question the user has at that moment: what it does, what to choose, what happens if they change it.
- One or two short sentences; no essential information that exists only in a tooltip (touch screens and keyboards may never show it).

## Labels and placeholders

- Labels are short nouns or questions and stay visible. Placeholders show an example format, never the label.
- Mark optional fields as optional rather than marking required ones, when most fields are required.

## Permission prompts

- Before the system prompt (camera, notifications, location), explain the benefit in one line and let the user choose the moment. "Turn on notifications to hear when a client pays."
- If they decline, the product still works, and you say how to turn it on later.

## Notifications

- Lead with the news, then the action: "Acme paid invoice #1042 ($1,200). View payment".
- Group frequent events; let users control frequency in one place.

## Upgrade prompts and paywalls

- Say what they hit, what the paid plan adds that solves it, and the price or a link to it. "Reports older than 30 days are on the Pro plan ($20 a month). See plans".
- The decline option is neutral: "Not now". Never a shaming line.

## Cancellation and downgrade

- Say what they keep, what they lose and when. Offer a pause or a cheaper plan once, then let them leave.
- The cancel path must be as easy to find as the sign-up path.

## Accessibility notes

- Error and status messages are announced to screen readers (tied to the field, or a live region for toasts).
- Never refer to colour or position alone ("fields in red").
- Link and button text makes sense out of context: "Download the March invoice", not "Click here".
- Use plain words; aim for text a 12-year-old could read, except where the audience needs precise technical terms.
