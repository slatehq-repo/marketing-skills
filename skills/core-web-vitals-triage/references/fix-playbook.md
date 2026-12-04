# Fix playbook: from cause to fix

Pick the fix that matches the cause you observed. A ticket that lists ten generic speed tips gets none of them done.

## LCP (Largest Contentful Paint)

First find the LCP element (the lab report names it). Then split its time into four phases and fix the longest one. As a rough guide for a healthy page, server response and resource load take most of the time, while load delay and render delay are close to zero.

| Phase | What it measures | Typical causes | Fixes |
|---|---|---|---|
| Server response (TTFB) | Request sent until the first byte of HTML | Uncached HTML, slow database or rendering on the server, redirects before the page, visitors far from the server | Cache HTML at the CDN edge, cache rendered pages, remove redirect hops on landing URLs, move work out of the request |
| Load delay | First byte until the LCP resource starts loading | Hero image set as a CSS background, inserted by JavaScript, lazy-loaded, or behind a carousel script | Put the hero in the HTML as `<img>`, remove `loading="lazy"` from it, add `fetchpriority="high"`, preload a background image, render the hero on the server |
| Load duration | Download time of the LCP resource | Oversized images, old formats, no responsive sizes, slow image host | Serve AVIF or WebP, `srcset` and `sizes` so phones get small files, compress, use an image CDN |
| Render delay | Resource loaded until it is painted | Render-blocking CSS or scripts, web fonts for text heroes, anti-flicker snippets from testing tools, waiting on hydration | Inline critical CSS, defer or async non-critical scripts, `font-display: swap` or `optional`, limit anti-flicker timeouts, render the hero without waiting for the app bundle |

If the LCP element is text, the cause is usually fonts or render-blocking resources, not images. If it changes between visits (a rotating banner, a consent dialog), fix what visitors see most often.

## CLS (Cumulative Layout Shift)

Find the elements that move. The lab report lists shifting elements; the above-the-fold screenshot shows banners and bars.

| Cause | Fix |
|---|---|
| Images, videos or iframes without dimensions | Set `width` and `height` attributes, or CSS `aspect-ratio` |
| Ads, embeds and widgets that load late | Reserve their space with a fixed `min-height` slot |
| Cookie or consent banners and promo bars pushing content down | Overlay them (fixed position, usually at the bottom) or reserve their space in the first render |
| Web fonts swapping and reflowing text | Preload the main font, match the fallback's metrics (`size-adjust`, ascent and descent overrides), or `font-display: optional` |
| Content inserted above what is already on screen (personalisation, "related" blocks, notices) | Insert below the fold or into reserved space |
| Animations that change `top`, `left`, `width` or `height` | Animate `transform` and `opacity` instead |

Pages that can't use the browser's back/forward cache (for example because of `unload` handlers or `Cache-Control: no-store` on HTML) miss an instant reload that helps every metric; fix that where it is easy.

## INP (Interaction to Next Paint)

INP measures how long the page takes to respond visibly to clicks, taps and key presses, across the whole visit. Lab tests don't click, so use them only for hints; real-user data shows which interaction is slow and why.

| Cause | Signal | Fix |
|---|---|---|
| Long tasks blocking the main thread | Long tasks over 50 ms, high total blocking time in the lab | Break work into smaller tasks and yield to the browser between them; defer work that isn't needed for the next frame |
| Heavy event handlers | One interaction triggers large re-renders or synchronous work | Do the minimum to update the screen first, run the rest after the next paint |
| Third-party scripts | Tag managers, chat widgets, session recording, testing tools on the main thread | Remove unused tags, load widgets on first interaction or when idle, audit the tag manager container |
| Hydration in JavaScript frameworks | Early clicks are slow while the bundle hydrates | Code-split, hydrate parts of the page progressively, move static parts to server-rendered output |
| Very large DOM | Several thousand nodes; every update is slow | Paginate or virtualise long lists, remove hidden duplicate markup (desktop and mobile menus both in the DOM) |

For real-user attribution, the `web-vitals` JavaScript library's attribution build reports the element interacted with, the script responsible and the time spent in input delay, processing and presentation. Send it to analytics for a week, then rank interactions by count and duration.

## Tags and consent

Marketing tags are a frequent root cause for both CLS and INP. Before a developer ticket, list every third-party script on the template, who owns it and whether it is still used. Removing one unused tag often beats a week of code changes. A consent banner that loads before the page and shifts it is a CLS bug; one that blocks the main thread on accept is an INP bug.

## Ticket format

| Field | Content |
|---|---|
| Title | `<Template>: <metric> <p75 value> on <mobile/desktop>` |
| Sample URLs | 2 or 3 representative pages |
| Field data | Value, source, date window, data level |
| Evidence | LCP element and slowest phase, shifting selectors, or slow interactions and scripts |
| Fix | One specific change, in the template |
| Expected effect | What changes in the loading sequence, in plain words |
| Owner | Front end, back end, platform or marketing operations |
| Verify | Lab check on release; field check 28 days after release; "Validate fix" in Search Console |
