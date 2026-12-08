---
name: technical-seo
description: "Plan and verify search intent, crawlability, metadata, international SEO and measurement."
---

# Technical and content SEO
Apply to new public sites, redesigns, new routes, catalogue, localization, migrations and material content changes. Growth SEO owns strategy and evidence; architect implements rendering decisions; developer and tester verify actual outputs. Use current official search engine guidance, not arbitrary SEO scores. No ranking guarantees, doorway pages, keyword stuffing, fake reviews or fabricated search-volume data.
## Plan
Map real audience questions and search intent to pages and conversions; differentiate by original useful content and substantiated claims. Define URL map, title, meta description, main heading, internal links, image alt, social preview, indexability, locale and structured data eligibility per route. Use descriptive slugs, semantic HTML, accessible text and crawlable href links. Prefer static/SSR for meaningful public content; client-rendered interactions are fine if important content remains discoverable. Don't put indexable content only in animations, canvas or modal clicks.
## Implementation
- Unique accurate title and description per indexable page, meaningful headings, canonical absolute URLs consistent with redirects/internal links/sitemap, real 200/404/410 status and 301/308 migrations; avoid soft 404s, chains and conflicting noindex/canonical. Canonical is a hint. Ensure HTTPS and consistent host/trailing slash rules.
- XML sitemap of intended canonical indexable 200 URLs only; valid absolute URLs, truthful lastmod if used, correct host/base path; expose sitemap in robots.txt where appropriate. robots.txt controls crawling not confidentiality or reliable de-indexing. For staging use authentication and/or correct noindex (crawler must access to see noindex). Remove launch noindex only with owner approval.
- Pagination for indexable content: stable distinct URLs (e.g. ?page=2), sequential href links, self-canonical pages, server-rendered list or equivalent reliably crawlable content. Don't canonicalize all pages to page 1. Control facet combinations with explicit strategy; avoid crawl traps. Interactive client-only demo pagination is not an indexable catalogue.
- Multilingual: separate URLs per locale, correct lang, reciprocal self-inclusive hreflang and x-default where relevant, matching canonical per language, meaningful translations. Don't redirect solely by IP; provide user language controls.
- Structured data: use eligible Schema.org types only for visible verified facts, validate with relevant tools; no fake Product offers, reviews or ratings. Open Graph/Twitter image metadata with absolute URL and accessible fallback; social preview is not a ranking guarantee.
- Images: descriptive alt where informative, dimensions, responsive formats, lazy below fold; prioritize LCP; no lazy LCP hero. Verify CWV targets (field p75 LCP <=2.5s, INP <=200ms, CLS <=0.1) with lab proxies before launch.
## Acceptance
Crawl intended routes and compare sitemap, status, canonical, meta robots, internal links, title/description, hreflang, schema and rendered HTML; check mobile content parity, no-JS critical content, 404 and redirects. For production verify Search Console ownership with approval, submit sitemap, inspect representative URLs, monitor indexing, queries, impressions, clicks, CTR, qualified conversions and field performance. No fabricated search metrics; privacy-aware measurement and consent reviewed before trackers. Record missing credentials or post-deploy evidence as BLOCKED/pending, not pass. SEO is not a promise of traffic.
## Primary references
- https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
- https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading
- https://developers.google.com/search/docs/specialty/international/localized-versions
- https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- https://developers.google.com/search/docs/crawling-indexing/block-indexing
