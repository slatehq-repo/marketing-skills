---
name: form-cro
description: "Raises completions on lead, demo, contact, quote and gated-content forms without hurting lead quality: justifies every field against who uses it before the next human touch, decides keep, make optional, move after submit, enrich or remove, fixes labels, errors, phone layout and the button, chooses single or multi-step by rule, and plans the moment after submit. Returns a field table, a finished form spec and scored fixes with ship-or-test decisions, guarded by meeting or pipeline rate. Use when someone says their demo form doesn't convert, asks which form fields to cut, whether to ask for phone number or company size, whether to use a multi-step form, or wants a lead form review."
license: MIT
compatibility: "Any AI agent. Needs the form (URL, screenshot or field list); form-start and submit numbers and lead-quality data from the CRM make the decisions measurable."
metadata:
  title: "Form CRO"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, query_pages (Slate MCP); Screenshot, Web research, Pages and site analytics, and HubSpot sync in the Slate app"
  homepage: "https://slatehq.com/skills/form-cro"
  author: "Slate"
  version: "1.0.0"
---

# Form CRO

Gets more of the right people through a lead, demo, contact or download form. Each field has to earn its place by naming who uses it, and when, before the next human touch; fields that fail are made optional, moved after the submit, filled by enrichment, or removed. Then the form's mechanics are fixed: labels, errors, phone keyboards, the button and what happens after it. Generic form advice says "fewer fields". This skill says which fields, checks the answer with sales, and measures the result on qualified meetings or pipeline, not on raw submissions.

## When to use

- "Our demo form doesn't convert", "which fields should we cut", "should we ask for phone number", "company size field", "multi-step form or not", "form abandonment", "review our contact form", "too many junk leads from this form".
- Demo and sales-contact forms, quote requests, gated content and webinar registrations, newsletter boxes, application forms.
- Not for forms that create an account: use `signup-flow-cro`. Not for the page around the form: use `page-cro-audit`.
- Not for deciding whether content should be gated at all: use `lead-magnet-builder`.

## What you need

Required:
- **The form**: URL, screenshot or field list, with which fields are required.
- **What happens after submit**: who receives the lead, how fast, and what the next step is (a call, an email, a download).

Ask for, or assume and state:
- **Field usage**: for each field, the person or system that uses it (routing, scoring, a rep's call prep) and when.
- **Numbers for the last 28 days**: form views, starts and submits, by device and source; field-level drop-off if the form tool records it.
- **Quality numbers**: meetings held, sales-qualified leads or pipeline from this form. Without them, any field removal that might affect quality is a test, not a ship.
- **Tools**: the form tool (native, HubSpot, Marketo, Typeform…) and whether enrichment is available.
- **Rules**: consent and privacy requirements in the markets you sell to.

## Data and tools

- **In Slate:** Screenshot captures the page and form as a desktop visitor sees it. Web research reads the page and competitors' equivalent forms. Pages and site analytics give GA4 sessions and key events (form submissions) per page and channel. HubSpot sync gives contacts, companies, deals and pipeline: ask Cowork to compare deals and pipeline from contacts who came through this form, provided HubSpot records which form a contact submitted.
- **With the Slate MCP server:** `screenshot_page` with `screenshot_type: "fullPage"`; `web_research` with `action: "scrape"` for the copy (embedded forms that load by script may not appear; confirm fields from the screenshot); `query_pages` with `view: "list"`, `search` set to the page path, and `filters.channel_group`. CRM data isn't available through MCP; use the Slate app.
- **Without Slate:** screenshots, the form tool's analytics, and a CRM export of leads by form with their outcome.

## Procedure

1. **Set the real goal.** Name the outcome the form feeds (qualified meeting, sales-accepted lead, download plus nurture) and the guardrail: the rate at which submissions become that outcome. A form change that doubles submits and halves meetings is a loss.
2. **Build the field table.** For each field: required or optional, who uses it, when, and whether it can be inferred (company and size from the email domain or enrichment, country from the browser) or can wait (asked on the call, on the thank-you page, or the next time the person converts). Decide:
   - **Keep required**: a named person or system uses it before the next human touch, and nothing else can supply it.
   - **Optional**: useful but not needed now.
   - **After submit**: ask on the confirmation page, where a skip costs nothing.
   - **Enrich**: fill it automatically.
   - **Remove**: nobody uses it.
   Share the table with sales before removing anything; fields cut without them come back within a month.
3. **Handle the high-friction fields by rule.** Phone: optional unless a call is the very next step, and then say why ("so we can confirm your time"). Company size and revenue: enrich, or offer few, plain ranges. Free-text "tell us about your project": optional, with a prompt. Job title: a short pick-list or enrichment. Budget: rarely on a first form. Work-email-only: blocks real buyers on free mail; prefer to flag such leads for review instead.
4. **Fix the mechanics.** One column. Visible labels above fields, never placeholder-only. Correct input types and autofill attributes so phones show the right keyboard. Required or optional marked clearly. Errors shown inline after leaving the field, saying how to fix it, without clearing what was typed. No visible CAPTCHA unless spam forces it. Big enough tap targets.
5. **Fix the words around the form.** A heading that says what the visitor gets. A button that names the outcome ("Book my demo", "Send me the guide"), not "Submit". A line under it: what happens next and how fast ("A specialist replies within one business day"), plus a short privacy note with the consent wording your markets need.
6. **Decide single or multi-step.** Keep one step for four fields or fewer. Use multi-step when more fields are truly needed or answers route the lead: easiest question first, email early so a partial entry can be followed up where consent allows, a progress indicator, three steps at most.
7. **Fix what happens after submit.** For demo forms, let qualified leads book a time immediately instead of waiting for an email. Every form: a confirmation page that confirms, sets expectations, and offers one next step; a confirmation email with what was promised.
8. **Score and decide.** Score each fix on impact, confidence and effort (1–5, effort 5 = least work) and multiply. Ship mechanics and copy fixes. Test field removals that could change lead quality, and run them long enough to see meeting or pipeline rates (often four weeks or more after the last submit); hand them to `ab-test-designer`.

## Output

```markdown
## Form review: <form name / URL>, <date>
Goal: <outcome>. Guardrail: <submit-to-meeting or pipeline rate>. Data: <source, window> or "no numbers".

### Field table
| Field | Required now | Used by / when | Infer or wait? | Decision |

### Form spec
- Heading:
- Fields, in order (label · type · required · help text · error message):
- Button:
- Line under button:
- Privacy and consent:
- Steps (if multi-step):
- Confirmation page and email:

### Fixes
| # | Fix | Evidence | I | C | E | Score | Ship or test | Guardrail |

### Measurement
Views → starts → submits by device; submit-to-<outcome> rate by form version; read on <date>.
```

## Quality checks

- Every required field in the new spec names its user and moment.
- Sales has seen the field table, or the report says it still needs their sign-off.
- Lead quality is a guardrail on every field change, with a date to read it.
- The phone version was checked: keyboards, tap targets, error display.
- Consent and privacy wording was kept or improved, never dropped to cut length.
- The confirmation step was reviewed, not just the form.

## Common mistakes

- **Measuring submissions.** The business result is meetings and pipeline; judge every change on those.
- **Cutting fields behind sales' back.** They return the next quarter, with resentment. Agree the table first.
- **Placeholder labels.** They vanish on typing, hurt accessibility and cause errors.
- **"Submit".** The button should say what the visitor gets.
- **A dead-end thank-you.** The moment after submit is when intent is highest; offer the booking or the next step.
- **Copying another company's field count.** The right number depends on what your next step needs.

## Related skills

- `page-cro-audit`: the page around the form.
- `signup-flow-cro`: forms that create an account.
- `cta-optimizer`: the button label and the line under it.
- `ux-microcopy`: labels, help text and error messages.
- `lead-scoring-model`: decide which fields scoring really needs.
- `ab-test-designer`: plan a field-removal test with a lead-quality guardrail.
