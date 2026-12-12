# Reference technology profiles
Candidates, not mandatory defaults or current-version endorsements. Preserve existing approved stack unless a material trigger justifies change. Confirm official docs, license, security and host compatibility for actual selected versions.

| Level | Experience | Candidates | Escalation condition |
|---|---|---|---|
| 1 Essential | informational / corporate | semantic HTML, CSS, native APIs | required dynamic interactions |
| 2 Premium | editorial / portfolio | Astro or existing SSR/static stack, CSS, selective GSAP | coordinated multi-scene timelines |
| 3 Cinematic | immersive product or artist | GSAP ScrollTrigger, CSS/WAAPI, video/sequence | real-time 3D uniquely required |
| 4 Experimental | interactive 3D | Three.js / R3F where React appropriate, GLSL | prove benefits vs lower tier |

Next.js or other SSR framework is a candidate for dynamic React apps, not automatic default for brochure sites. TypeScript where supported; Motion for React-specific transitions, Lenis optional only if native scrolling remains usable. Playwright for browser/visual regression, Lighthouse lab diagnostics; field targets p75 LCP <=2.5s, INP <=200ms, CLS <=0.1 (field data is not a lab score). Storybook optional when component scale warrants. Define asset/JS budgets per route and test representative hardware. Sources: https://web.dev/articles/vitals ; https://gsap.com/docs/v3/ ; https://playwright.dev/docs/test-snapshots ; https://threejs.org/docs/ ; https://docs.astro.build/ . Revalidate when adopting.
