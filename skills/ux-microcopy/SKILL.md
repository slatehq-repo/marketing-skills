---
name: ux-microcopy
description: "Writes and reviews interface copy in the product's voice: onboarding steps, empty states, error messages, tooltips, confirmation dialogs, loading and success states, permission prompts and notifications. Each string follows a pattern for its job, is checked for clarity, next step, length, consistent terms, tone and accessibility, and is delivered as a string table ready for design and engineering. Use when someone asks what a button, error or empty state should say, for onboarding copy, tooltip text, a confirmation dialog, UX writing or a microcopy review."
license: MIT
compatibility: "Any AI agent. Screenshots or a list of strings with their context are enough; nothing to connect."
metadata:
  title: "UX microcopy"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, screenshot_page (Slate MCP); Brand Kit and Screenshot in the Slate app"
  homepage: "https://slatehq.com/skills/ux-microcopy"
  author: "Slate"
  version: "1.0.0"
---

# UX microcopy

Writes the small words inside a product: the button that confirms a delete, the error that tells someone why their payment failed, the empty screen a new user sees first, the tooltip that explains a setting. Each string is written for the moment it appears, using a pattern for its job, in the product's voice with the tone adjusted to how the user feels at that moment. Every string is checked for clarity, next step, length, consistent terms and accessibility, and the result is a string table engineering can paste in. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your voice and product terms.

## When to use

- "What should this button say", "write the error messages for checkout", "empty state copy", "onboarding copy", "tooltip text", "confirmation dialog for delete", "review our UX copy", "make our errors less robotic".
- A new feature before it ships, a flow with high drop-off, or an inconsistent product that calls one thing three names.
- Not for marketing page buttons: use `cta-optimizer`.
- Not for activation strategy (which steps, in what order): use `onboarding-activation-cro`.
- Not for onboarding emails: use `onboarding-emails`.
- Not for the brand's voice definition itself: use `brand-voice`.

## What you need

Required:
- **The screens or flow**: screenshots, a design file export, or a list of strings with where and when each appears.
- **What the user is trying to do** at each point.

Ask for, or assume and state:
- **Voice**: a voice guide or 3-5 existing strings the team likes. Default: plain, calm, direct, second person.
- **Terminology**: the product's names for its objects (workspace, project, seat) and any glossary.
- **Constraints**: character limits per component, platform rules (iOS, Android, web), languages it will be translated into.
- **Error causes**: for each error, what actually went wrong and what fixes it. Engineering usually knows; copy can't fix an error nobody has explained.

## Data and tools

- **In Slate:** Brand Kit gives the voice, the audience and the product's own terms. Screenshot captures public screens (sign-up, pricing, marketing site) as users see them.
- **With the Slate MCP server:** `get_brand_context` for voice and terms; `screenshot_page` for public pages only. Screens behind a login need the user's screenshots.
- **Without Slate:** the user shares screenshots, a design file export or a string list, plus the voice guide if one exists.

## Procedure

1. **Inventory the strings.** For each: an ID, the screen, the trigger (when it appears), the component (button, error, toast, tooltip), the user's goal and likely feeling, the character limit.
2. **Fix the terms.** Build or confirm a short glossary: one word per concept, the verbs for common actions (create, edit, delete, remove, archive), sentence case, "you" for the user, "we" for the company only where a person would say it. Note every place the product currently uses two words for one thing.
3. **Set the tone for each moment.** The voice stays the same; the tone moves with the user's state (table below).
4. **Write each string** with the pattern for its component in `references/microcopy-patterns.md`. Put the words that carry the meaning first; people scan the first two or three.
5. **Check each string** against the six checks below. Fix failures, then cut every word that doesn't change the meaning.
6. **Check for translation.** No sentences built from fragments, variables placed where word order can change, plural forms handled, room for longer text (German or Finnish often run 30% longer than English, and short labels more), no idioms or puns.
7. **Deliver the string table** with a note per string where the choice isn't obvious, and a list of product questions copy can't answer (an error whose cause is unknown, a limit nobody has decided).

## Decision rules

**Tone by moment**

| Moment | User feels | Tone | Avoid |
|---|---|---|---|
| First use, empty states | Curious, unsure | Encouraging, specific | Cute filler, "Oops" |
| Routine action | Neutral | Brief | Explaining the obvious |
| Success | Relieved | Brief, warm | Celebration bigger than the task |
| Error the user can fix | Frustrated | Calm, direct | Blame, jokes, codes without a fix |
| System failure | Annoyed, worried | Plain, accountable | Vague "Something went wrong" alone |
| Destructive action | Cautious | Serious, exact | Ambiguous buttons like "OK" |
| Payment or data loss | Anxious | Exact, reassuring with facts | Humour of any kind |

**Six checks for every string** (pass or fail):
1. **Clear**: one meaning, no jargon or internal names.
2. **Actionable**: says what to do next, or why nothing needs doing.
3. **Concise**: fits the limit; the key words come first.
4. **Consistent**: uses the glossary terms and the same label as the button it refers to.
5. **Kind**: no blame ("You entered an invalid…"), no jokes when something broke.
6. **Accessible**: makes sense read aloud by a screen reader, doesn't rely on colour or position ("the red button below"), link text says where it goes.

**Buttons**: verb + object ("Delete project", "Send invoice"). In a dialog, the confirming button repeats the action from the title; "Cancel" always means "do nothing". Destructive buttons name what will be destroyed.

## Examples

Illustrative before and after:

| Component | Before | After |
|---|---|---|
| Form error | Invalid input | Enter a date after today, for example 14 March |
| Payment error | Transaction failed (code 402) | Your card was declined. Try another card, or ask your bank why it was blocked. |
| Empty state, first use | No data | No invoices yet. Create your first one, or import them from a CSV. |
| Empty search | No results found | No invoices match "Acme". Check the spelling, or search by invoice number. |
| Delete dialog | Are you sure? [OK] [Cancel] | Delete "Q3 report"? Anyone with the link will lose access. This can't be undone. [Delete report] [Cancel] |
| Tooltip | Sync frequency setting | How often we pull new orders from Shopify. Every 15 minutes is enough for most stores. |
| Loading (long) | Loading... | Importing 2,400 contacts. This takes about a minute; you can leave this page. |

## Output

```markdown
## Microcopy: <feature or flow>, <date>
Voice reference: ... Glossary: <term = meaning; term to avoid>

| ID | Screen | Trigger | Component | Copy | Chars | Tone | Notes |

### Alternatives worth testing
| ID | Option A | Option B | What we'd learn |

### Terminology fixes
- "<old term>" → "<glossary term>" on <screens>

### Questions for product or engineering
- <ID>: we need the real cause of this error before the copy can say how to fix it.
```

## Quality checks

- Every string passed all six checks.
- Every error says what happened and what to do; none show only a code.
- Every dialog's confirming button names the action; no "OK" on destructive actions.
- The glossary is applied everywhere; no object has two names.
- Character limits are met for every component, with room for translation.
- Nothing promises behaviour the product doesn't have ("We'll remind you" only if it does).
- No humour in errors, payments, data loss or security messages.

## Common mistakes

- **Writing without the cause.** "Something went wrong" is what's left when nobody asked engineering why. Ask, then write.
- **Blaming the user.** "You entered an invalid email" versus "Enter an email like name@company.com": the second helps.
- **Cute everywhere.** A joke on the empty dashboard is fine once; on the failed payment screen it is not.
- **Placeholder text as the label.** It disappears on typing and fails screen readers. Keep a visible label.
- **Vague confirmations.** "Are you sure?" with OK and Cancel makes the user read the question twice.
- **Concatenated strings.** "You have " + n + " items" breaks in languages with different word order and plurals.
- **Shaming the opt-out.** "No thanks, I don't like saving money" pressures users and erodes trust; give a neutral decline.

## Related skills

- `brand-voice`: define the voice before writing product copy.
- `onboarding-activation-cro`: choose the onboarding steps the copy describes.
- `cta-optimizer`: buttons and asks on marketing pages.
- `onboarding-emails`: the emails that pair with in-product onboarding.
- `signup-flow-cro`: the sign-up form and its errors in conversion terms.
- `transcreation`: adapt the strings for other markets.
- `copy-editing`: a final line edit for consistency across the product.
