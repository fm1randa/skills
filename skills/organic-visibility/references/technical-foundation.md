# Technical foundation: being found

The **found** gate. A page passes it when a crawler can reach it through a link,
read its content in the first HTML response, keep it in the index, and tell it
apart from every other URL. Adapted from the Primo Academy trail (CC BY-SA 4.0,
see [the license note](LICENSE-primo-academy.md)), plus what Thayto's sites do.

## The pipeline, and where each failure lives

Crawl (follows `<a href>`) -> Render (runs JavaScript, in a slower separate
queue) -> Index (keeps what is good and unique) -> Rank (orders candidates per
query). A failure stops every later stage, and each stage has its own fix, so
name the stage before fixing anything.

| Symptom in Search Console        | Stage   | First thing to check                                  |
| -------------------------------- | ------- | ----------------------------------------------------- |
| URL unknown                      | Crawl   | Internal links to it; sitemap entry                   |
| Discovered / crawled, not indexed | Index   | Duplicate, canonical pointing away, thin content      |
| Indexed, no impressions          | Rank    | Relevance and quality, not indexing                   |
| Impressions, low CTR             | Snippet | Title and description (see answer-and-citation-writing) |

## Rendering

- The crawler receives HTML. Content that exists only after client-side
  JavaScript waits in the render queue and is sometimes indexed empty.
- Public pages are SSR or SSG; CSR is a deliberate choice for pages behind
  login. Check with `curl -s <url>` or `view-source:`: the title, H1, main text,
  links and JSON-LD must already be there.
- Every route has its own `<title>`, description and self-referencing canonical
  in the server response. A shell title shared by all routes, or one global
  canonical pointing at the home page, collapses the site into one page.
- Unknown routes return a real `404`. A `200` "not found" page is a soft 404 and
  fills the index with empty URLs. Test: `curl -sI <origin>/definitely-not-a-page`.
- Path routing (`/plans`), never hash routing (`/#/plans`), for public pages.
- Content behind tabs, "load more" and accordions that render on click may not
  exist for the crawler; ship it in the HTML (a `<details>` element is fine).
- Never block `/assets/`, `/_next/` or other JS/CSS paths in `robots.txt`: the
  renderer needs them.

## Indexing controls

- `robots.txt` controls **access** ("do not visit"); `<meta name="robots">` and
  the `X-Robots-Tag` header control **indexing** ("do not keep").
- To remove a page, keep it crawlable and add `noindex`. Blocking it in
  `robots.txt` hides the `noindex` and the URL can stay indexed without a
  snippet.
- `X-Robots-Tag: noindex` covers PDFs and other non-HTML files.
- `robots.txt` is public and is not access control. Disallow app routes
  (editor, account, checkout, print, personal URLs) to save crawl budget, as
  AjustaCV does; protect them with authentication.
- Put the `Sitemap:` line in `robots.txt`.
- AI crawlers are covered in [machine-readable-layer](machine-readable-layer.md).

## Canonical, redirects and duplicates

- One absolute, self-referencing `<link rel="canonical">` per page. Parameter
  and UTM variants point to the clean URL.
- Canonical is a hint to robots; a `301` moves people and signals. Use `301`
  when an old URL goes away, consolidations included.
- Never let two pages point their canonicals at each other.
- `hreflang` sits beside canonical, never instead of it: each language version
  is canonical to itself and lists its siblings plus `x-default`. Thayto's sites
  publish pt-BR, `/en` and `/es` versions with localized slugs
  (`/cartas/o-sol`, `/en/cards/the-sun`), translating the term people search,
  not the word.
- The sitemap lists canonical URLs only, all returning `200`.
- Moving a URL that already ranks or gets cited is the hardest change to undo.
  Do it only with a `301`, updated internal links and a reason.

## Sitemap and internal links

- The sitemap says a page exists; internal links say why it matters. An
  orphan page (no internal link in) stays weak even when listed.
- `<lastmod>` comes from the real content change date (publish date, last
  content commit), never from the build time. Google ignores `priority` and
  `changefreq`.
- Over 50,000 URLs or 50 MB, split into a sitemap index. Image entries
  (`image:image`) tie images to their page.
- Links are `<a href>` with descriptive anchor text ("headline examples for
  nurses", not "click here"). `onclick` navigation is invisible to crawlers.
- Every important page sits within three clicks of the home page.
- Hub and spoke: a hub links to every spoke; every spoke links back to the hub,
  to sibling spokes and to the offer. Thayto's programmatic pages each carry a
  "More about <entity>" block (the other page types for the same entity) and an
  "Other professions" block (the same page type for related entities): about 20
  internal links per page.
- AjustaCV's `/recursos` page indexes every article by theme plus reading
  trails by situation ("never called for interviews", "failed the Gupy
  screening"): one hub that makes the whole site reachable in two clicks.

## Core Web Vitals

Thayto names them as a lever on all three of SEO, AEO and GEO.

| Metric | Question         | Good    | Poor     |
| ------ | ---------------- | ------- | -------- |
| LCP    | Did it load?     | <= 2.5 s | > 4.0 s |
| INP    | Did it respond?  | <= 200 ms | > 500 ms |
| CLS    | Did it jump?     | <= 0.1  | > 0.25   |

- Google grades the 75th percentile of real sessions (CrUX). Lighthouse on a
  developer laptop diagnoses causes; it does not say how users fare. Collect
  field data with the `web-vitals` library when CrUX has no data.
- LCP: oversized hero image, no `fetchpriority="high"`/preload, slow TTFB
  (cache or CDN), render-blocking fonts.
- INP: heavy click handlers, large re-renders, third-party scripts on the main
  thread; break long tasks up.
- CLS: reserve space (image `width`/`height`, video aspect ratio, cookie banner
  overlay, font metrics). Start here; it is the cheapest fix.
- Long cache on static HTML helps: Thayto's Next.js sites serve pages behind a
  CDN with `s-maxage`.

## Domain hygiene

- Use your own domain. A platform subdomain (`*.web.app`, `*.vercel.app`)
  builds authority for someone else.
- One canonical host (`https`, with or without `www`), the other variants
  `301` to it.
- Verify the domain in Search Console and Bing Webmaster Tools and submit the
  sitemap in both; Bing's index feeds several AI engines.

## Audit checklist for this gate

For each URL in scope, from the raw HTML:

1. Status `200`, no redirect chain.
2. Title, description and H1 present and specific to the page.
3. Canonical absolute, self-referencing (or deliberately pointing to the
   winner), matching the sitemap entry.
4. No `noindex` or `robots.txt` block on a page meant to rank.
5. Main content, links and JSON-LD present without JavaScript.
6. At least one internal link in, with descriptive anchor text.
7. For the site: unknown routes return `404`; sitemap URLs all return `200`;
   CWV p75 within "good" on mobile.
