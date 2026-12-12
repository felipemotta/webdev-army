# Search visibility templates

These files illustrate how a production website can tell search engines which pages to discover. They are **not deployable as-is**.

## Before publishing

1. Replace reserved `example.invalid` URLs with your verified canonical domain.
2. Review actual routes, indexing choices and response status codes.
3. Publish `sitemap.xml` and `robots.txt` at the appropriate host/root.
4. Verify the live files before submitting the sitemap to Search Console.

The demo websites are intentionally `noindex` and have no production XML sitemap. Do not submit their sample URLs.

For production catalogue pagination, use distinct crawlable URLs, real links and self-canonicals where appropriate (for example `/products/?page=2`), with server-rendered or statically generated content. The legacy demo uses client-side pagination for usability only.

[Technical SEO skill](../../.agents/skills/technical-seo/SKILL.md) · [SEO guide](../../docs/21-site-architecture-seo.md)
