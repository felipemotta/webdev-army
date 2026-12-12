# Website design system

A good website makes it clear what visitors should understand or do next. Design the page around that journey, then adapt the composition to the screen and the brand.

## Choose sections for a reason

The site is composed of sections with a specific user or business outcome, not a fixed template. Choose only sections that support the intended journey.

| Section | Job to be done |
| --- | --- |
| Hero | Communicate the unique value proposition and primary action |
| Products / services | Make the offering easy to understand and explore |
| Benefits | Explain why it matters to the visitor |
| Proof | Build trust using real evidence, not invented testimonials |
| About / story | Establish identity and emotional connection |
| FAQ | Resolve meaningful objections and uncertainty |
| Contact / conversion | Turn interest into a clear next step |
| Footer | Essential navigation, social channels and applicable legal links |

## Design for different screens

![Illustrative responsive website sections on mobile, tablet and desktop](responsive-layout.svg)

| Mobile | Tablet | Desktop |
| --- | --- | --- |
| 320–767 CSS px | 768–1023 CSS px | 1024 CSS px and above |
| Content-first stacking | Adaptive two-column layouts | Fluid grids, generous whitespace |

These ranges and arrangements are illustrative defaults; actual breakpoints follow content, not device labels. Use semantic HTML, fluid type and spacing, CSS Grid/Flexbox, responsive images, centralized design tokens, accessible navigation, stable section anchors and reduced-motion support. Viewport-height sections must be able to grow; never clip translated or zoomed content. Prefer progressive enhancement, meaningful empty/error/loading states and minimal third-party JavaScript.

**Verification matrix:** 320, 375, 390, 768, 1024, 1440 and 1920 CSS px; portrait and landscape; 200% zoom and 320 CSS px reflow where applicable; Chromium, Firefox and WebKit when available. Save representative screenshots and verify keyboard, focus, touch, long translations, no overflow and conversion journeys. Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/). See [responsive design skill](../.agents/skills/responsive-design/SKILL.md).

## Technical performance targets

| LCP — Loading | INP — Responsiveness | CLS — Stability |
| :---: | :---: | :---: |
| **≤ 2.5 s** | **≤ 200 ms** | **≤ 0.1** |

[Core Web Vitals](https://web.dev/articles/vitals) targets are measured at the 75th percentile of real visits. Laboratory measurements before launch are useful proxies, not proof of field performance. Initial JS and total transfer budgets should reflect the site's actual needs; the skill defines default simple-site budgets of 150 KiB compressed JS and 1 MiB total initial transfer.

---

[Main README](../README.md) · [All chapters](README.md)

## Premium viewport-aware experience
See [premium experience and motion](20-premium-experience.md). Use minimum viewport height for selected narrative sections, fluid gutters and wider visual canvases; legal and content-heavy pages grow naturally. Avoid nested portrait padding and mandatory snap.
