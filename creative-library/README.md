# Creative component library

Reuse proven animation behavior instead of rebuilding it for each website. The library uses native browser ES modules with no runtime package dependency. It provides behavior, not a fixed visual style.

## What is included?

| Primitive | Purpose |
| --- | --- |
| Bounded scroll progress | Link an animation to progress through a section |
| Pointer tilt | Respond to pointer position with a subtle perspective effect |
| Reveal | Introduce visual content when it enters the viewport |

Each controller returns a cleanup function. Keep semantic content visible without JavaScript; use CSS design tokens and static/reduced-motion fallbacks. The [registry](registry.json) links the implementation, contract and test for each primitive.

## Try it locally

From the repository root, use an approved local server:

```bash
python -m http.server 8080 --bind 127.0.0.1
```

Open `http://127.0.0.1:8080/creative-library/demo/`. The demo uses original CSS/SVG illustration and is not a complete production site.

## Verify before reuse

With Node.js 18+:

```bash
node --test creative-library/tests/motion.test.mjs
```

If Playwright is already approved and installed in your project, adapt the [browser checks](tests/browser-checks.md). The kit does not install browser tools automatically. These are starter primitives, not certified production components; read the contracts and verify G2, G3, G6 and G12 in the target stack.

[Creative studio](../docs/23-creative-studio.md) · [Main README](../README.md)
