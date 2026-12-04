# Page CRO checklist

Walk the page in this order. The order follows how much each area usually decides the outcome, not how easy it is to check. For each check: what to look at, the evidence that confirms a problem, and the usual fix. Write a finding only when you have the evidence.

## 1. Message match (traffic to page)

| Check | Evidence of a problem | Usual fix |
|---|---|---|
| The headline repeats the promise of the ad, email or search that sent the visitor, in similar words | Ad says "free payroll audit", page says "All-in-one HR platform" | Mirror the promise in the headline; build a separate page per major promise |
| The offer in the ad is on the page, visible without scrolling | The discount, trial or download named in the ad is missing or buried | Put the offer in the first screen |
| The audience in the ad matches the page | Ad targets clinics, page shows retail examples | Swap examples, logos and images for the audience's own |

Without the traffic source you can't run this section: list it under "Couldn't check".

## 2. First screen (desktop and phone)

- What it is, who it's for, what you get, what to do next: all four answerable without scrolling.
- One primary action. Count the competing links and buttons in the first screen; more than one equal-weight action splits attention.
- The primary button is visible on a phone without scrolling, not pushed down by a hero image or a cookie banner.
- The image or video shows the product or the outcome, not a stock photo that could sit on any site.

## 3. Value and specificity

- The main benefit is an outcome the buyer cares about, in their words, with a number or a concrete detail where one is true.
- Claims are specific enough to be believed: "reports in 10 minutes" beats "save time".
- The page says how it's different from the obvious alternative (including doing nothing or a spreadsheet).
- Jargon, internal product names and acronyms the visitor wouldn't know are flagged.

## 4. Proof

- Some proof sits close to the first claim (a logo bar, a rating, a short quote) and deeper proof sits near the main call to action.
- Testimonials name a person, role and company, and talk about a result, not "great product".
- Case-study numbers have a context (who, how long, compared with what).
- The proof matches the visitor's segment and size.
- Use `trust-signal-audit` when proof is the main gap.

## 5. Objections

- The three to five reasons people don't act are answered on the page: price or value, "will it work for us", effort to switch or set up, risk if it fails, security or compliance for B2B.
- Answers sit where the doubt arises (setup effort next to the "how it works" section), not only in a footer FAQ.
- Source the objections from sales calls, chat logs, reviews or support tickets when available; otherwise mark them as assumed.

## 6. The call to action

- The button says what happens on click ("Start free trial", "Get the report", "Book a 20-minute demo"), not "Submit" or "Learn more".
- The main call to action repeats after each major section on long pages.
- A secondary action exists for visitors who aren't ready (watch the 2-minute tour, see pricing), visibly lower in weight.
- A line under the button removes the last doubt when it's true ("No card needed", "Cancel any time", "Reply within one business day").

## 7. Friction

- Form fields: count them; every field must be needed before the next human or product step (`form-cro` for the full method).
- Surprises: a price, a card request, a sales call or an account wall the visitor didn't expect.
- Navigation and exits on paid landing pages: a full site menu gives visitors many ways out. Test removing it on paid pages; keep it on organic pages that people browse.
- Pop-ups that open before the visitor has read anything, or that cover the call to action on phones.
- Broken links, console errors, a form that fails on one browser: defects, always Ship.

## 8. Speed and the phone view

- The first screen appears quickly on a mid-range phone. A large hero video or uncompressed image is the usual cause; use `core-web-vitals-triage` for detail.
- Text is readable without zooming, tap targets are big enough to hit, nothing overflows sideways.
- Comparison tables and multi-column sections still make sense when stacked.
- Sticky elements (chat widgets, banners) don't cover the call to action.

## 9. Trust at the moment of action

- Next to the form or button: a privacy line, what happens next, and response time or trial terms.
- Payment or security marks only where payment or sensitive data is asked for, and only if they're real.

## 10. After the click

- The confirmation page or message says what happens next and offers one useful next step (book the call now, open the product, read one guide).
- The conversion is tracked: the event fires once per real conversion. An untracked page can't be improved with numbers; flag it as the first fix.
- Paid click IDs and UTM parameters survive to the form or sign-up, or attribution breaks.

## Page-type notes

- **Homepage:** serves several audiences. Check that each main audience finds its path in one click and that the headline names the category.
- **Campaign landing page:** one audience, one offer, one action. Remove what doesn't serve that action.
- **Feature or use-case page:** each feature tied to an outcome and an example; a path to try or see it.
- **Blog post:** the call to action matches the post's topic and the reader's stage; an inline offer at a natural break beats a generic sidebar banner.
