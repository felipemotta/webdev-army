# UI and design systems

Choose styling and component layers independently of frontend runtime. Match brand references, visual hierarchy, content density, accessibility and the complexity of interactions. Use tokens for colors, type, spacing and motion; avoid generic template aesthetics.

| Candidate | Typical fit | Check |
|---|---|---|
| Native CSS / CSS Modules | Bespoke editorial or artistic UI, low dependencies | Consistent tokens, maintainable organization, browser support |
| Tailwind CSS | Utility-driven styling and consistent design tokens | Generated CSS, readability, team conventions; not a visual identity |
| Radix UI / equivalent headless primitives | Custom dialogs, menus and complex controls | Framework compatibility, correct composition and manual accessibility |
| shadcn/ui | Customizable app components in a supported ecosystem | Copied code ownership, dependencies and brand adaptation |
| Material UI | React applications aligned with a structured component system | Visual fit, JS/style cost, accessibility and override burden |
| Bootstrap | Conventional UI or existing Bootstrap code | Customization and unnecessary bundled assets |

No UI library guarantees accessibility. Test keyboard, focus, contrast, zoom, touch, locale expansion and screen-reader behavior. Use native controls when they meet requirements. Compare production CSS/JS sizes and representative component performance; prefer a custom design layer over a component suite when complexity is low.

Official starting points: https://developer.mozilla.org/en-US/docs/Web/CSS ; https://tailwindcss.com/docs ; https://www.radix-ui.com/primitives/docs/overview/introduction ; https://ui.shadcn.com/docs ; https://mui.com/material-ui/ ; https://getbootstrap.com/docs/ . Verify versions, license and supported frameworks.
