# Rendering and hosting strategies

| Strategy | When to consider | Trade-offs to verify |
|---|---|---|
| Static HTML / SSG | Marketing, documentation, catalogue, public content | Build frequency, freshness, route volume, cacheability |
| Static + interactive islands | Mostly public content with limited widgets | Hydration boundaries, duplicated runtime and widget UX |
| SSR | Request-time data, personalized or frequently changing pages | TTFB, caching, server cost, data isolation, hydration |
| Incremental / on-demand regeneration | Large public content with bounded freshness | Platform-specific support, stale content, invalidation and failure behavior |
| CSR / SPA | Rich application workflows | Initial JS and startup, direct routes, crawlability, auth and error states |
| Hybrid | Different needs per route | Complexity of mixed boundaries, caching and tests |

Choose per route. Preserve semantic markup and progressive enhancement where practical. Do not cache private responses publicly. Verify host support, headers, redirects, locale paths and deep links; avoid using a server-only feature on a static-only host. Compare actual production builds, not framework marketing. References: https://web.dev/articles/rendering-on-the-web ; https://web.dev/articles/vitals ; official framework and hosting docs.
