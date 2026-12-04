# Facets, platform notes and product markup

## Filter decision table

| Filter URL | Searched on its own? | Products listed | Index it? | How |
|---|---|---|---|---|
| One attribute people search with the category ("waterproof hiking boots", "red dresses") | Yes | 6 or more | Yes | Static, crawlable URL; own title, H1, short intro; self-canonical; linked from the parent category |
| Two attributes ("women's waterproof hiking boots") | Yes, with real volume | 6 or more | Yes, case by case | As above; cap the number of such pages and review them quarterly |
| Any attribute nobody searches with the category | No | Any | No | Filter applied without a new crawlable link, or `noindex, follow`, or canonical to the parent |
| Three or more attributes combined | Rarely | Few | No | Not crawlable |
| Sort, view, page size | Never | — | No | Parameters not linked as crawlable links; canonical to the unsorted URL |
| Price ranges | Rarely | — | No | As above |
| Brand within a category ("Nike running shoes") | Often | 6 or more | Usually yes | Treat as a category page, or use the brand page if it is better |

Pick one method per URL type and stick to it. A URL blocked in robots.txt can't be crawled, so its `noindex` or canonical is never read; blocking suits huge parameter spaces that are already out of the index, not pages you are trying to remove.

Keep parameter order consistent (`?colour=red&size=10`, never also `?size=10&colour=red`), and make the indexable filter pages static paths where the platform allows (`/hiking-boots/waterproof`).

## Platform notes

- **Shopify:** products are reachable at `/products/<handle>` and through collection paths (`/collections/<c>/products/<handle>`). The theme canonicalises to `/products/<handle>`; make internal links in collection grids use that URL too where the theme allows. Filter and sort URLs are parameters on collection pages: don't link them as crawlable links. Shopify sets the `robots.txt`; edit it through the theme's `robots.txt.liquid` only with care.
- **WooCommerce:** product category and tag archives can duplicate each other; `?orderby=` and filter plugin parameters multiply listing URLs. Noindex tag archives that duplicate categories, and set the filter plugin to avoid crawlable parameter links.
- **Magento / Adobe Commerce:** layered navigation creates parameter combinations at scale; use the platform's canonical settings for categories and products, and decide which attribute pages to expose as static URLs.
- **BigCommerce:** check faceted search settings for crawlable filter links; product URLs can include category paths depending on settings: pick one pattern and redirect the others.
- **Custom:** apply the table above directly in routing and templates.

## Out-of-stock and discontinued

| Situation | Action |
|---|---|
| Temporarily out of stock | Keep the page, `availability` set to out of stock, back-in-stock alert, links to alternatives |
| Discontinued, direct successor | 301 to the successor |
| Discontinued, no successor, page has links or traffic | 301 to the closest category |
| Discontinued, no successor, no links or traffic | 410 (or 404), removed from the sitemap |
| Seasonal | Keep the same URL each season; mark availability |

## Product markup example

Fill from the page's own data at render time; every value must be visible on the page.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "<Brand> <Product> <key attribute>",
  "image": ["https://<store>/images/<product>-1.jpg"],
  "description": "<the page's description>",
  "sku": "<sku>",
  "gtin13": "<gtin>",
  "brand": { "@type": "Brand", "name": "<Brand>" },
  "aggregateRating": { "@type": "AggregateRating", "ratingValue": "<shown rating>", "reviewCount": "<shown count>" },
  "offers": {
    "@type": "Offer",
    "url": "https://<store>/products/<handle>",
    "priceCurrency": "<currency>",
    "price": "<price>",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "shippingDetails": { "@type": "OfferShippingDetails", "shippingDestination": { "@type": "DefinedRegion", "addressCountry": "<country>" } },
    "hasMerchantReturnPolicy": { "@type": "MerchantReturnPolicy", "applicableCountry": "<country>", "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow", "merchantReturnDays": "<days>" }
  }
}
```

Leave out `aggregateRating` when no reviews are shown. For variants, use the platform's product group markup (`ProductGroup` with `hasVariant`) if it supports it; otherwise mark up the selected variant. Add `BreadcrumbList` matching the visible breadcrumb on categories and products. Test each template, not each product, with the Rich Results Test, then spot-check ten products.

## Title patterns

- Category: `<Category in searcher's words> | <Store>`; with a filter page: `<Attribute> <Category> | <Store>`.
- Product: `<Brand> <Product> <key attribute or model> | <Store>`.
- Keep under about 60 characters; drop the store name before dropping the attribute.
- Never the same title on two indexable URLs; the bulk rewrite checks for duplicates.
