---
name: cta-optimizer
description: "Rewrites button and call-to-action copy so each ask matches the reader's intent and buying stage and says truthfully what happens on click: label, the friction line under the button, secondary CTA and placement, scored on a 10-point rubric, with variants and a test plan. Use when someone asks for better CTA copy, button text, what the button should say, why nobody clicks, demo versus trial wording, or CTAs for a page, email or ad."
license: MIT
compatibility: "Any AI agent. Nothing to connect; a page URL or screenshot helps."
metadata:
  title: "CTA optimizer"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, screenshot_page (Slate MCP); Brand Kit, Web research and Screenshot in the Slate app"
  homepage: "https://slatehq.com/skills/cta-optimizer"
  author: "Slate"
  version: "1.0.0"
---

# CTA optimizer

Rewrites calls to action so each one asks for a step the reader is ready to take, names what they get, and tells the truth about what happens next. It looks at the whole ask, not just the label: the line under the button that answers the last worry, the secondary option for readers who aren't ready, and where each CTA sits on the page. Every CTA is scored on a short rubric, and the output comes with variants and a test plan measured on completed actions, not clicks. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your CTAs, audience and voice.

## When to use

- "What should this button say", "better CTA copy", "nobody clicks our CTA", "demo or trial wording", "CTAs for this page", "email CTA", "our buttons all say Get started".
- A page, email, ad, pop-up or in-app prompt whose ask underperforms or feels wrong.
- Not for the whole page: use `landing-page-copy`.
- Not for in-product buttons, errors and empty states: use `ux-microcopy`.
- Not for the form behind the button: use `form-cro`.
- Not when the offer itself is weak: use `offer-design`.

## What you need

Required:
- **Where each CTA lives**: page, email or ad, and its position (nav, hero, mid-page, end, sticky, inline).
- **What happens after the click**: the real next screen (a form with 7 fields, a calendar, a sign-up that asks for a card, a PDF).

Ask for, or assume and state:
- **The reader's stage**: arriving from what, knowing what. Default from the traffic source.
- **Current CTA copy** and any numbers (click rate, completion rate).
- **Friction facts** you may state: card required or not, trial length, cancellation terms, time to set up, what the demo covers.
- **Voice** and any CTA wording the brand already uses.

## Data and tools

- **In Slate:** Brand Kit gives the brand's CTA text and destinations, audience and voice. Screenshot shows how the button looks in place; Web research reads the page and the competitor CTAs for the same offer.
- **With the Slate MCP server:** `get_brand_context`; `screenshot_page` (`screenshot_type: "aboveTheFold"` or `"fullPage"`); `web_research` with `action: "scrape"` and `extract_mode: "json"`, which lists a page's calls to action.
- **Without Slate:** the user pastes the CTAs with their positions or shares a screenshot; the agent's web fetch for competitor pages.

## Procedure

1. **Inventory every CTA** on the asset: position, label, the line around it, destination. Note duplicates that point to different places.
2. **Write down the click promise** of each: what the label implies will happen. Compare it with what actually happens. A mismatch ("Get started" opening a sales form) is the first fix.
3. **Place the reader on the commitment ladder** (below) for each position. The hero of a cold ad page and the end of a pricing page are different stages, so they can carry different asks.
4. **Choose one primary action** per asset and, where readers aren't ready, one lower-commitment secondary. Everything else becomes a text link or goes.
5. **Write 3-5 label options** per primary CTA: verb + what they get + qualifier if it lowers risk ("Start my 14-day trial"). Keep labels to about 2-5 words; the line under the button carries the rest.
6. **Write the friction line**: one short line that answers the top worry at that moment, only with true facts ("No card needed", "Takes 2 minutes", "You'll pick a time on the next screen").
7. **Score each option** on the rubric and keep the best two for testing.
8. **Check consistency**: the nav, hero and final CTA use the same label for the same action; the button rhymes with the headline above it.
9. **Write the test plan**: one change per test, the metric (completed sign-ups, booked demos, downloads, not clicks alone), and the guardrail metric (lead quality, trial-to-paid).

## Decision rules

**Commitment ladder**: match the ask to the reader.

| Reader | Typical asks | Example labels |
|---|---|---|
| Doesn't know the problem yet | Read, watch, subscribe | Read the 5-minute guide |
| Knows the problem, not the solutions | Get a resource, use a free tool | Get the checklist, Check my site free |
| Comparing solutions | See it work, compare | Watch the 2-minute tour, Compare plans |
| Knows the product | Try it, get pricing, talk to someone | Start my free trial, Get pricing for my team |
| Ready to buy | Buy, book, upgrade | Buy now, Book my onboarding call |

Asking a cold reader to "Book a demo" skips three steps; offer the demo as secondary and a lower step as primary.

**CTA rubric** (0-2 each; ship at 8+):

| Check | 0 | 2 |
|---|---|---|
| Says what they get | "Submit" | "Get my audit" |
| Matches the stage | Asks too much too soon | A step this reader will take |
| True click promise | Label and next screen differ | The next screen is exactly what the label said |
| Specific | "Learn more" | Names the thing, the time or the format |
| Friction answered | Silent about the top worry | A true line answers it |

**Labels to replace**: Submit, Click here, Learn more, Get started (when the next step is a sales form), Contact us (when you mean a demo), Sign up (when the reader gets a trial). First person ("Start my trial") often beats second person; treat that as a test, not a rule.

## Examples

Illustrative before and after, made-up products:

| Before | After | Line under the button | Why |
|---|---|---|---|
| Submit | Get my free SEO audit | Report in your inbox in 10 minutes | Names what they get and when |
| Learn more | See how the routing works | 2-minute video, no sign-up | Specific; sets the cost of the click |
| Get started | Book a 20-minute demo | Pick a time on the next screen | The next screen is a calendar, so say so |
| Sign up | Start my 14-day trial | No card needed. Cancel in two clicks. | True facts that remove the top two worries |
| Buy now (on a cold ad page) | Primary: Try it free for 30 days. Secondary: See plans and prices | | The reader isn't at the buy stage yet |
| Contact sales | Get pricing for 50+ seats | We reply within one business day | Says why they'd contact sales and what happens |

Add the reply time or setup time only when it's what really happens.

## Output

```markdown
## CTA review: <asset>, <date>
Primary action: ... Secondary: ...

### Inventory
| Position | Current label | Current line | Destination | Click promise matches? | Stage |

### Recommendations
| Position | New label | Line under the button | Score | Reason |

### Variants for testing
| CTA | Control | Variant | Metric | Guardrail |

### Removed or demoted
- <CTA>: <why>
```

## Quality checks

- Every label says what the reader gets or does; none are "Submit", "Click here" or a bare "Learn more".
- Every click promise matches the real next screen.
- One primary action per asset; the same action has the same label everywhere.
- Friction lines contain only facts the user confirmed.
- The ask fits the reader's stage at that position.
- Tests are measured on completed actions, with a quality guardrail.

## Common mistakes

- **Optimising the label, ignoring the next screen.** A perfect button that opens a 12-field form still loses. Flag the form for `form-cro`.
- **Inflating clicks.** "Get instant access" that leads to a sales call wins clicks and loses trust; measure the completed action.
- **Too many equal buttons.** Three primaries means no primary.
- **A cold ask.** "Book a demo" on a blog post asks strangers for 30 minutes.
- **Fake friction-killers.** "Cancel anytime" when cancelling takes a phone call is a broken promise.
- **Copying a famous button.** What worked on someone else's page worked for their reader at their stage.

## Related skills

- `landing-page-copy`: the page the CTA sits in.
- `ux-microcopy`: buttons, confirmations and errors inside the product.
- `form-cro`: the form after the click.
- `offer-design`: when the thing being offered is the problem.
- `headline-generator`: the headline the button must match.
- `ab-test-designer`: sample size and stopping rules for the CTA test.
- `marketing-psychology`: honest ways to lower the commitment of the ask.
