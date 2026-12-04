# Location page anatomy

Default order for a location page. Skip a section when there is nothing true to put in it; never fill it with generic text.

## Sections

| # | Section | What goes in it | Length |
|---|---|---|---|
| 1 | Answer first | What the business does here, how fast, how to reach it, and one real fact about this place. | 40–80 words |
| 2 | The work done here | The job types done in this location (from records), each with the substance: what fails, how it is diagnosed, what the fix involves, what waiting costs. | 200–500 words |
| 3 | What's different here | Only sourced local conditions that change the work: permit rules, building age, water hardness, climate, a local regulation or rebate. Link the source. | 60–200 words |
| 4 | Proof | Reviews that name the place (verbatim, 40 words or fewer, with month and year), a short job story or case study, real photos with captions. | 100–300 words |
| 5 | Coverage and response | Areas or postcodes covered, honest response or travel time, hours, emergency availability exactly as the owner confirms it. | 40–120 words |
| 6 | Pricing | The structure: call-out fee, minimum, free quotes or not, any local price difference. Amounts only if the business publishes them. | 30–100 words |
| 7 | Questions | Real questions from calls, reviews or the results page for this location. Skip if there are none. | 60–200 words |
| 8 | Contact | Tap-to-call, form or booking, hours. One primary action. | — |

Physical location pages add: full address, a map, opening hours, parking and access, the team at that location, and photos of the premises.

B2B region or country pages replace sections 2–6 with what really differs in that market: local entity or office, local compliance and data residency, currency and pricing, local integrations or partners, local customers (named with permission), support hours in that time zone.

## Title, meta and H1

- Title: `<Service> in <Location> | <Brand>`; 60 characters or fewer.
- H1: `<Service> in <Location>`, said once and plainly.
- Meta description: the answer-first line shortened to about 150 characters.

## Filler test

Before publishing, cut any sentence that:
- would read the same on another town's page of the same site;
- would read the same on a different trade's site;
- describes the booking or call process rather than the work (keep at most one short contact block per page);
- states local trivia that doesn't change the job.

## Markup examples

A physical location: one `LocalBusiness` subtype per real address, with its own `@id`, linked to the company.

```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "@id": "https://example.com/locations/leeds#location",
  "name": "<Brand> Leeds",
  "parentOrganization": { "@id": "https://example.com/#organization" },
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "<street>",
    "addressLocality": "Leeds",
    "postalCode": "<postcode>",
    "addressCountry": "GB"
  },
  "telephone": "<phone>",
  "url": "https://example.com/locations/leeds",
  "openingHoursSpecification": [
    { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:30", "closes": "18:00" }
  ]
}
```

A service-area page: the service and where it is offered, provided by the one business entity. No address for the town.

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Boiler repair",
  "provider": { "@id": "https://example.com/#organization" },
  "areaServed": { "@type": "City", "name": "Harrogate" },
  "url": "https://example.com/boiler-repair/harrogate"
}
```

Rules: nothing in the markup that a visitor can't see on the page; no `aggregateRating` built from the business's own reviews about itself; `BreadcrumbList` matching the URL path.

## Duplicate check, by hand or with a script

1. Copy each page's body text and replace every location name (and nearby place names) with `<PLACE>`.
2. Split into sentences and normalise (lowercase, trim punctuation).
3. For each pair of pages: shared sentences ÷ sentences in the shorter page.
4. Over about 30%: the template is carrying the page. Add proof or merge.
