---
name: premium-web-experience
description: "Design brand-led, viewport-aware editorial and product experiences."
---

# Premium web experience
Apply to new websites, redesigns and material visual changes. Derive principles, not Apple branding, assets, fonts, copy, layouts or implementation. Apple HIG is native-platform guidance, not a web standard. Use the owner's reference to identify purpose, not imitate trade dress.
## Section contract
For each section record objective, content, visual focal point, CTA, reading order, composition per viewport, height policy, motion, fallback and acceptance test. Distinguish immersive hero/story chapters from content-driven/legal/catalogue sections; do not force all sections to one viewport. Use large intentional product imagery, restrained hierarchy, editorial rhythm, coherent spacing and visually distinct sections. Show one meaningful focal point at a time. Define design tokens, responsive typography and image art direction; no generic template grids unless justified.
## Viewport and portrait
- Full-bleed section backgrounds, inner readable text measure (typically 45–75ch), broad visual canvas; use fluid gutters e.g. clamp(12px, 3vw, 64px), safe-area insets and content-aware max widths. On 320–480px portrait use most of the width, not desktop padding plus nested gutters. In tablet portrait use the available width before stacking; avoid a tiny centered column. Respect readable text and controls.
- Hero/story minimum height: 100vh fallback then 100svh minus actual sticky header height; use min-height, never fixed-height clipping. Use dvh only if live resizing is intentional and tested. Prefer content-first overflow, natural document scroll and no mandatory scroll snap. Adjust for landscape, browser chrome, keyboard, notch, zoom, large text and translated text. Do not put critical CTAs outside accessible flow.
- Use responsive grid, flexible images, intrinsic aspect ratios and clamp() type; no horizontal overflow except intentional accessible carousels. Separate text max-width from visual canvas; avoid full-width long prose. Use scroll-margin and skip links; prevent header covering targets.
## Verify
Review actual screenshots at 320, 375, 390, 430, 768 portrait/landscape, 1024, 1440 and 1920, plus short mobile heights and 200% zoom / 320 CSS px reflow. Record viewport, gutter, content overflow, section minimum height, readability, touch target and navigation evidence; test with long translations. Aim WCAG 2.2 AA and comfortable 44px targets where feasible (AA minimum criteria separately). Escalate clipped content and weak visual hierarchy; ask owner to approve meaningful direction. No claim of Apple equivalence.
## Sources
- https://developer.apple.com/design/human-interface-guidelines/design-principles
- https://developer.apple.com/design/human-interface-guidelines/layout
- https://developer.apple.com/design/human-interface-guidelines/motion
- https://www.apple.com/chde/macbook-neo/ (experience reference, not source code)
- https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/length
- https://www.w3.org/TR/WCAG22/

For material visual work also use art-direction, visual-reference-analysis, design-system-governance and visual-quality-evaluation. G12 augments existing checks.
