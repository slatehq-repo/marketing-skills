# Facts page template

Fill every `<…>` from a confirmed source. Delete a section rather than leave it vague. Each sentence names the company, so it still makes sense when quoted alone. All values below are placeholders.

```markdown
# <Brand> facts

Last updated: <day month year>. Questions or corrections: <press email>.

## What <Brand> is
<Brand> is <category word> for <audience> that <main job, in plain words>.
<Brand> is not <the thing people confuse it with>.
<Brand> was formerly called <old name> (renamed <month year>).   ← only if true

## Who it is for
- <Brand> is built for <role or business type>, from <size> to <size>.
- <Brand> is not designed for <who it doesn't serve>.

## Products
- <Product 1>: <what it does, one sentence>. <link>
- <Product 2>: <…>

## Pricing (as of <month year>)
- <Brand> has <n> plans: <Plan A>, <Plan B>, <Plan C>.
- Paid plans start at <currency amount> per <user/month, or unit>, billed <monthly/annually>.
- <Free plan or free trial: length and limits>.
- Full and current prices: <pricing page link>.

## Integrations and platforms
- <Brand> connects with <the 5–10 integrations buyers ask about>. Full list: <link>.
- <Brand> runs on <web, iOS, Android, desktop>; available in <languages> and <regions>.

## Security and compliance (as of <month year>)
- <Certification> report <issued/renewed month year>; <data residency options>.
- Details: <security page link>.

## Company
- Founded: <year>, in <city, country>, by <founder names with roles>.
- Headquarters: <city, country>. Team: <range or exact, as of date>.
- Ownership and funding: <only what is public, with source link>.

## Customers (as of <month year>)
- <n> paying customers in <n> countries.          ← only with a dated internal source
- Customers include <names>.                       ← only with written permission

## Common misconceptions
- <Brand> does not <wrong claim AI engines or people repeat>. <The correct fact.>

## Brand basics
- Name: written "<Brand>" (<capitalisation notes>), pronounced <…>.
- Boilerplate: <two-sentence description for press>.
- Logos and images: <link to press kit>.

## Contact
- Sales: <link or email>. Support: <link>. Press: <email>.
```

## Structured data

Add one JSON-LD block, with values matching the visible text:

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "<Brand>",
      "alternateName": ["<former name>"],
      "url": "https://example.com",
      "logo": "https://example.com/logo.png",
      "description": "<one-line description from the page>",
      "foundingDate": "<YYYY>",
      "founder": [{"@type": "Person", "name": "<Founder>"}],
      "address": {"@type": "PostalAddress", "addressLocality": "<City>", "addressCountry": "<CC>"},
      "sameAs": ["<Wikidata URL>", "<LinkedIn URL>", "<Crunchbase URL>"]
    },
    {
      "@type": "AboutPage",
      "url": "https://example.com/facts",
      "name": "<Brand> facts",
      "dateModified": "<YYYY-MM-DD>",
      "about": {"@id": "https://example.com/#organization"}
    }
  ]
}
```

For software, add a `SoftwareApplication` (or `Product`) item with `offers` (`price`, `priceCurrency`) for each public plan. Use `FAQPage` only if the page shows the questions and answers as visible text.

## Facts register (kept by the team, not published)

| Fact | Value | Source | Owner | Last checked | Review trigger |
|---|---|---|---|---|---|
| Starting price | <…> | Pricing page / billing system | <name> | <date> | Any pricing change |
