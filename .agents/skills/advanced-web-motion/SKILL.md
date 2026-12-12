---
name: advanced-web-motion
description: "Design scroll-driven product stories, holographic cards and fluid page transitions."
---

# Advanced web motion
Load premium-web-experience, technology-intelligence and responsive-design. Motion supports the story, interaction feedback or understanding; not a decorative requirement on every page. Write a motion specification with scene, purpose, input, start/end, duration/easing, property changes, interruption, desktop/touch/reduced motion, assets, performance budget and verification.
## Patterns
- Scroll-linked product story: sticky stage within a bounded story section, native scroll mapped to normalized progress; product rotation/scale/translation or layered reveals synchronized with narrative. Prefer CSS scroll-driven timelines with feature detection, then requestAnimationFrame + passive scroll and cached geometry or GSAP ScrollTrigger when justified. Keep narrative in real DOM and visible without JS; do not trap scroll. On compact/short viewports use shorter scenes or inline static panels. Reduced motion: static product and all chapter text. Never force scroll to watch an animation.
- Product image sequences: use original/licensed frames, responsive resolution, poster first, progressive decode, limited prefetch and bounded memory; compare CSS transform, SVG, video, canvas, WebGL/Three.js only if necessary. Do not download Apple frames or copy their proprietary code. Canvas must have semantic equivalent.
- Holographic collectible/product cards: pointer-relative tilt with CSS custom properties and restrained iridescent gradient/specular layer, transform perspective, no flash; decoration aria-hidden, card content stays readable. Limit angle (~6–10 degrees), clamp values, reset on leave/blur and disable for coarse pointers and reduced motion. Touch/keyboard gets same content and actions; no required hover. No motion that obscures text or changes layout.
- Pagination and transitions: use actual page state and predictable URLs/history when appropriate; keep controls persistent or restore focus; announce result count once, disable boundaries, reset page on filter, preserve stable layout. Animate new content using short opacity/transform or View Transitions API with fallback. Cancel prior animation on rapid input. For SEO-indexable pagination use real crawlable links and distinct server-rendered URLs, not fragment-only JS. No blocking animations or artificial delays.
## Performance and acceptance
Prefer compositor-friendly transform/opacity, avoid per-frame layout reads/writes, avoid large blur/filter layers, stop offscreen work and release resources. Test rapid pagination, reverse scrolling, resize, mobile touch, keyboard, reduced-motion changes, no-JS fallback, low-end throttled profiles, actual frame times/long tasks and asset transfer. Target smooth frame pacing; report measurements rather than claiming 60fps. Never autoplay persistent decorative motion without appropriate stop/pause; honor WCAG and keep flash below thresholds. Baseline with no effect; downgrade if budget fails.
## Sources
- https://developer.apple.com/design/human-interface-guidelines/motion
- https://developer.apple.com/design/human-interface-guidelines/accessibility
- https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations
- https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API
- https://www.w3.org/TR/WCAG22/

For cinematic work also load motion-choreography and creative-component-reuse; consult registry before implementing a new effect.
