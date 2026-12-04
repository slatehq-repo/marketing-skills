# JSON-LD templates and Google's required fields

Templates use `example.com` and `<angle-bracket>` slots. Every slot must be replaced by a real, visible fact or the property removed; never ship a slot. Google's requirements change: confirm against the type's page in Google Search Central before relying on a rich result.

## Required and recommended fields (Google)

| Type | Google feature | Required by Google | Recommended |
|---|---|---|---|
| Organization | Logo and details in knowledge panels | None | `name`, `url`, `logo`, `sameAs`, `legalName`, `contactPoint`, `address` |
| Article, BlogPosting, NewsArticle | Article (better title, image and date display) | None | `headline`, `image`, `datePublished`, `dateModified`, `author` (with `name` and `url`) |
| Product (snippet) | Product snippet (price, rating, availability) | `name`, plus one of `offers`, `review` or `aggregateRating` | `brand`, `sku` or `gtin`, `image`, `description` |
| Product (merchant listing) | Shopping results | `name`, `image`, `offers` with `price` and `priceCurrency` | `availability`, `brand`, `gtin`, `shippingDetails`, `hasMerchantReturnPolicy` |
| SoftwareApplication | Software app | `name`, `offers.price` (0 when free; add `priceCurrency` above 0), and `aggregateRating` or `review` | `applicationCategory`, `operatingSystem` |
| BreadcrumbList | Breadcrumb | `itemListElement` of `ListItem`, each with `position`, `name` and `item` (the last item may omit `item`) | None |
| FAQPage | None for ordinary sites | n/a | Use only when the page is a visible list of questions and answers |
| WebSite | Site name in results | None | `name`, `alternateName`, `url` |

A SaaS product page without genuine user ratings can't earn the Software app rich result. Still add SoftwareApplication with `offers` for description, and say the rich result needs ratings.

## Homepage: Organization and WebSite

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "<Brand name>",
      "legalName": "<Registered company name>",
      "url": "https://example.com/",
      "logo": {
        "@type": "ImageObject",
        "url": "https://example.com/<logo>.png"
      },
      "sameAs": [
        "https://www.linkedin.com/company/<handle>",
        "https://x.com/<handle>"
      ],
      "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "customer support",
        "email": "<support address>"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com/",
      "name": "<Brand name>",
      "publisher": { "@id": "https://example.com/#organization" }
    }
  ]
}
```

Logo: an image at least 112 by 112 px, crawlable, at a stable URL. `sameAs`: only profiles the company controls.

## Blog post: BlogPosting with author and breadcrumb

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "BlogPosting",
      "@id": "https://example.com/blog/<slug>#article",
      "mainEntityOfPage": "https://example.com/blog/<slug>",
      "headline": "<Visible H1 or title>",
      "description": "<Meta description>",
      "image": ["https://example.com/<image>.jpg"],
      "datePublished": "<YYYY-MM-DDTHH:MM:SS+00:00>",
      "dateModified": "<YYYY-MM-DDTHH:MM:SS+00:00>",
      "author": {
        "@type": "Person",
        "name": "<Author name>",
        "url": "https://example.com/authors/<author-slug>"
      },
      "publisher": { "@id": "https://example.com/#organization" },
      "inLanguage": "en"
    },
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Blog", "item": "https://example.com/blog" },
        { "@type": "ListItem", "position": 2, "name": "<Post title>" }
      ]
    }
  ]
}
```

Dates must match the dates shown on the page and the sitemap's `lastmod`. Change `dateModified` only for real content changes. For several authors, use an array of Person objects.

## Product page: Product with Offer

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "@id": "https://example.com/products/<slug>#product",
  "name": "<Product name>",
  "image": ["https://example.com/<product>.jpg"],
  "description": "<Visible description>",
  "sku": "<SKU>",
  "gtin13": "<GTIN, if the product has one>",
  "brand": { "@type": "Brand", "name": "<Brand>" },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/products/<slug>",
    "price": "<49.00>",
    "priceCurrency": "<USD>",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition"
  }
}
```

Add `aggregateRating` only when the page shows ratings collected from your own customers, with `ratingValue` and `reviewCount` matching what is displayed. For variants (sizes, colours) use one `Offer` per variant or `ProductGroup` with `hasVariant`.

## SaaS product or app page: SoftwareApplication

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "@id": "https://example.com/#software",
  "name": "<Product name>",
  "applicationCategory": "BusinessApplication",
  "operatingSystem": "Web",
  "offers": {
    "@type": "Offer",
    "price": "<0 for a free plan, else the starting price>",
    "priceCurrency": "<USD>"
  },
  "provider": { "@id": "https://example.com/#organization" }
}
```

`applicationCategory` must be one of the values Google lists (for example `BusinessApplication`, `DeveloperApplication`, `DesignApplication`). Ratings: only first-party user ratings shown on the page; never a score copied from a review site.

## Question-and-answer page: FAQPage (description only)

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "<Question exactly as shown>",
      "acceptedAnswer": { "@type": "Answer", "text": "<Answer exactly as shown>" }
    }
  ]
}
```

Google doesn't show FAQ rich results for ordinary sites. Use this only when the questions and answers are visible on the page, and don't add it to every page with a short FAQ section. For pages where users post answers, Q&A or Discussion forum markup applies instead.

## Format rules

- Dates: ISO 8601 with a timezone offset.
- URLs: absolute, https, the canonical version.
- Prices: a number as a string, no currency symbol, `.` as the decimal separator.
- Currency: ISO 4217 (`USD`, `EUR`, `INR`).
- Enumerations: full schema.org URLs (`https://schema.org/InStock`).
- Language: `inLanguage` with the page's language code on translated pages.
