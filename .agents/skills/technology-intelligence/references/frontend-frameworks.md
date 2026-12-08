# Frontend framework catalogue

| Candidate | Typical fit | Check before committing |
|---|---|---|
| Vanilla HTML/CSS/JS | Small site or isolated widgets | Maintainability of repeated templates; native API compatibility |
| Astro | Content-first, marketing, multilingual, selectively interactive pages | Islands/hydration choices, routes and server adapter needs |
| SvelteKit | Interactive site or application | Rendering mode, ecosystem, team familiarity and hosting adapter |
| Next.js | React application, mixed server/client needs | Server vs client boundaries, caching, runtime/hosting, JS shipped |
| Nuxt | Vue content or application ecosystem | Rendering/hydration, modules and deployment adapter |
| Angular | Structured enterprise applications | Build size, complexity, organizational conventions |
| SolidJS / SolidStart | Fine-grained reactive UI / application | Ecosystem, long-term maintenance, rendering and hosting |
| Existing CMS / generator | Content editors, established workflows | Actual generated markup, editor experience, plugin and hosting security |

Do not choose a framework for one animation. Preserve working architecture absent measured or otherwise demonstrable benefit. Compare route-level rendering, hydration, page weight, responsive behavior, navigation, accessibility, i18n, content workflows, caching, observability and migration cost. Official docs: https://docs.astro.build/ ; https://svelte.dev/docs/kit ; https://nextjs.org/docs ; https://nuxt.com/docs ; https://angular.dev/ ; https://docs.solidjs.com/ . Verify current versions and compatibility when used.
