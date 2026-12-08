# Motion and animation intelligence

Assess intent per interaction, not an arbitrary website-wide level. Choose the lightest solution meeting the approved visual specification. A cinematic website may still use simple CSS for most elements.

| Level | Experience | Candidates | Acceptance evidence |
|---|---|---|---|
| 0 | No motion / static fallback | CSS layout | Complete meaningful content and actions |
| 1 | Hover, fades, simple reveals | CSS transitions/keyframes, Web Animations API | No layout shift, focus and reduced-motion support |
| 2 | Gestures, springs, layout transitions | Native APIs or Motion | Keyboard alternative, interrupted transitions, touch and frame timings |
| 3 | Cinematic timelines, parallax, synchronized scenes | GSAP/ScrollTrigger; native scroll-driven APIs where supported; Lenis only if justified | Native scroll, deep links, back navigation, mobile fallback, long-frame evidence |
| 4 | Interactive 3D or shader-driven scenes | CSS 3D if sufficient; Three.js/WebGL/WebGPU if needed | GPU/device capability, memory, context-loss/static fallback, accessible equivalent |
| Asset-specific | Authored vector or state-machine animation | Lottie or Rive | Asset/runtime size, accessible equivalent, editor/license constraints |

Prefer compositor-friendly transform/opacity where feasible, but profile rather than assuming GPU acceleration. Avoid forced layout, unnecessary continuous loops, scroll hijacking, blocking hero assets and expensive effects on mobile. Pause offscreen/hidden motion, respect prefers-reduced-motion, provide pause/stop where required, and avoid flashing content. Never conceal essential information behind animation. Test scrolling, focus, interruption, route transitions and reduced motion. For complex motion use representative production prototypes on low-end devices and compare frame timings, dropped frames/long tasks and memory; set project-specific budgets. CSS illustrations in the README do not constitute tests of listed libraries.

Official starting points: https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API ; https://motion.dev/docs ; https://gsap.com/docs/v3/ ; https://github.com/darkroomengineering/lenis ; https://airbnb.io/lottie/ ; https://rive.app/docs/ ; https://threejs.org/docs/ ; https://developer.mozilla.org/en-US/docs/Web/API/WebGPU_API . Verify current license, support and bundle impact.

## Advanced patterns
Use the canonical advanced-web-motion skill for bounded sticky scroll stories, pointer-relative holographic surfaces, interruption-safe page transitions, asset budgets and reduced-motion fallbacks. Compare native CSS timelines, requestAnimationFrame/WAAPI and GSAP before adding dependencies.
