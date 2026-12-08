# Professional site architecture and search visibility
The product, UX, SEO, architecture and legal roles share a route contract. The user-facing sitemap and machine-readable XML sitemap have distinct purposes.

```mermaid
flowchart TD
    H[Home] --> P[Products or services]
    H --> A[About / support]
    H --> F[Grouped footer]
    F --> S[HTML sitemap]
    F --> L[Legal pages as applicable]
    L --> PN[Privacy notice]
    L --> LN[Legal notice / imprint]
    L --> C[Cookies / settings]
    L --> T[Terms / consumer info]
    P --> X[Canonical indexable URLs]
    X --> XML[XML sitemap]
```

![Demo site map](example-site-map.png)

The legal pages are independently addressable and linked in every demo footer. They are clearly fictional and noindex. There is no tracking or consent-required storage in the supplied demo code; hosting can introduce additional processing. A real project requires jurisdiction-specific applicability, verified identity and data inventory before publishing legal copy. Cookies banners and terms are not automatically required.

## SEO delivery
| Phase | Evidence |
| --- | --- |
| Strategy | Audience/search intent, useful content, route matrix, conversion goal |
| Technical | Crawlable links, response codes, canonical, metadata, locale, robots, XML sitemap |
| Content | Accurate headings, original text, image alt, truthful structured data, social previews |
| Verification | Mobile and rendered HTML parity, link/crawl checks, indexing settings, lab performance |
| Launch | Owner-approved Search Console setup, sitemap submission and actual indexing/measurement |

Use [technical SEO](../.agents/skills/technical-seo/SKILL.md), [site architecture](../.agents/skills/site-architecture/SKILL.md), [site map template](../project/site-map.md), [SEO plan](../project/seo-plan.md) and [example sitemap/robots templates](../examples/seo-templates/README.md). Demo pagination is client-side, not a production indexable catalogue. Production indexable pages need distinct URLs and crawlable links. Do not publish reserved example domains.

References: [Google SEO starter guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide), [pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), [sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), [FDPIC cookie guidance](https://www.edoeb.admin.ch/en/factsheet-cookies).

[All chapters](README.md)
