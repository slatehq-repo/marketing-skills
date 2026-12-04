# Hreflang rules, errors and verdicts

## Valid values

- **Language**: ISO 639-1, two letters: `en`, `fr`, `de`, `ja`, `zh`, `pt`, `es`.
- **Optional region**: ISO 3166-1 alpha-2, two letters, after a hyphen: `en-GB`, `en-US`, `pt-BR`, `de-AT`, `es-MX`.
- **Optional script**: ISO 15924 for languages written in more than one script: `zh-Hans`, `zh-Hant`, `sr-Latn`.
- **x-default**: the page for users whose language matches no version (a selector page or a default version). Optional.
- Case doesn't matter (`en-gb` works), but the code must exist.
- A region alone (`gb`) is invalid. A language alone is fine when you don't target countries.

## Common errors

| Written | Problem | Use instead |
|---|---|---|
| `en-UK` | `UK` isn't an ISO 3166-1 code | `en-GB` |
| `jp`, `cn`, `kr` | Country codes used as languages | `ja`, `zh`, `ko` |
| `es-LA`, `es-419` | Latin America isn't a supported region code | Plain `es`, or one tag per country (`es-MX`, `es-AR`) |
| `en-EU`, `fr-EU` | EU isn't a country | Plain language, or one tag per country |
| `en_US` | Underscore instead of hyphen | `en-US` |
| `eng`, `fra` | Three-letter language codes | `en`, `fr` |
| `/fr/page` | Relative URL | `https://example.com/fr/page` |
| `de` pointing to two URLs | One code, two targets in one set | One URL per code |

## Where to declare

Use one method per set of URLs where possible. Mixing is allowed only when every source says the same thing.

**HTML head** (most pages). Every version carries the full set, itself included:

```html
<link rel="alternate" hreflang="en" href="https://example.com/pricing" />
<link rel="alternate" hreflang="fr" href="https://example.com/fr/pricing" />
<link rel="alternate" hreflang="de" href="https://example.com/de/pricing" />
<link rel="alternate" hreflang="x-default" href="https://example.com/pricing" />
```

**HTTP header** (PDFs and other non-HTML files):

```
Link: <https://example.com/guide.pdf>; rel="alternate"; hreflang="en", <https://example.com/fr/guide.pdf>; rel="alternate"; hreflang="fr"
```

**XML sitemap** (large sites; no change to templates). Each `<url>` lists every version, itself included, and the file declares the `xhtml` namespace:

```xml
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://example.com/pricing</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://example.com/pricing"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://example.com/fr/pricing"/>
  </url>
  <url>
    <loc>https://example.com/fr/pricing</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://example.com/pricing"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://example.com/fr/pricing"/>
  </url>
</urlset>
```

Sitemaps with hreflang grow fast; split them well below the 50,000-URL limit so they stay manageable.

## Checks per page

1. References itself with its own code.
2. Lists every other version of the page.
3. Every listed page links back with the same pair.
4. Every code is valid.
5. Every URL is absolute and uses the site's protocol and host.
6. Every target returns 200 without a redirect.
7. Every target is indexable: no noindex, not blocked by robots.txt.
8. Every target is canonical to itself.
9. No code points to two URLs; no URL appears under two codes in one set (except x-default sharing a URL with one version).
10. HTML, header and sitemap annotations agree.
11. The page's content language matches its code; `<html lang>` agrees.

## Severity

| Severity | Issues |
|---|---|
| Critical | Return links missing across a template; canonical pointing to another language version; targets that redirect, 404 or are noindexed across a template; invalid codes on a whole template; automatic redirects that hide versions from crawlers |
| High | Missing self-reference; relative URLs; HTML and sitemap disagree; one code pointing to two URLs; JavaScript-only hreflang that differs from the server HTML |
| Medium | Missing or odd x-default (for example pointing to a non-default language); `<html lang>` mismatch, which matters more for Bing; regional duplicates in the same language without hreflang |
| Low | Both HTML and sitemap used and in agreement (works, but two places to maintain); language-only codes where a region would be clearer |

## Verdict

- **BROKEN**: any Critical issue, or return links missing on more than half the sampled pages.
- **NEEDS FIXES**: any High issue, more than five Medium issues, or return links missing on more than a quarter of sampled pages.
- **PASS**: no Critical or High issues. List any Medium and Low issues as improvements.

## Notes

- Hreflang helps Google pick which version to show; it is not a way to raise rankings.
- Regional versions in the same language (`en-US`, `en-GB`) are near-duplicates; hreflang is what tells Google they are meant for different countries, so differentiate them (currency, spelling, contact details) where you can.
- Google picks the language from the content itself. A page whose text is mostly English but tagged `fr` sends a confusing signal.
