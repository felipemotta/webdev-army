# Animation intelligence

![Four animation complexity levels: micro-interactions, interactive motion, cinematic storytelling and immersive 3D](motion-levels.svg)

<details>
<summary>View a short animated illustration (optional motion)</summary>

![Three-second non-looping illustration of simple motion, spring-like movement, layered scenes and a rotating cube](motion-preview.gif)

These are generated visual illustrations, not live implementations of the named libraries and not performance benchmarks. The static diagram above provides the same information without motion.

</details>

| Level | Experience | Candidates |
| --- | --- | --- |
| 0 | Static or reduced-motion alternative | Native layout |
| 1 | Hover, fade, reveal | CSS transitions/keyframes, Web Animations API |
| 2 | Gestures, springs, layout transitions | Native APIs, Motion |
| 3 | Cinematic timelines and scroll-linked scenes | GSAP / ScrollTrigger, native scroll APIs where supported; Lenis only when justified |
| 4 | Interactive 3D and shaders | CSS 3D, Three.js, WebGL or WebGPU when needed |
| Asset-specific | Authored vector and state-driven animations | Lottie, Rive |

UX defines the purpose of each interaction and its mobile, lower-end device and reduced-motion alternatives. The architect selects the simplest adequate implementation. Performance profiles frame timing, long tasks, input latency and resource use as relevant. The tester verifies interruption, keyboard/touch, native scroll, deep links, fallback behavior and accessibility. See [animation catalogue](../.agents/skills/technology-intelligence/references/animation-libraries.md).

---

[Main README](../README.md) · [All chapters](README.md) · [Technology overview](07a-technology-overview.md)

## Runnable advanced interactions
See [Vela](../examples/04-product-story/PROMPT.md) for scroll-linked product motion and [Still Objects](../examples/02-catalogue/PROMPT.md) for holographic cards and pagination transitions. Apply [advanced motion skill](../.agents/skills/advanced-web-motion/SKILL.md).
