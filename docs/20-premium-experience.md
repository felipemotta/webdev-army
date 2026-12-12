# Premium experience and motion

Premium design is not about adding more effects. It is about clear composition, thoughtful pacing, strong visual identity and motion that supports the story.

## Design inspiration

Apple's product pages and Human Interface Guidelines are inspiration for visual hierarchy, adaptive layouts, accessibility and purposeful motion—not templates or official web skills. The army does not copy Apple branding or assets. See [Apple product reference](https://www.apple.com/chde/macbook-neo/), [layout](https://developer.apple.com/design/human-interface-guidelines/layout), [design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles), [motion](https://developer.apple.com/design/human-interface-guidelines/motion) and [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility). The HIG primarily addresses Apple's native platforms; the web adaptation is original. Community HIG skill packs exist, but no official Apple web-design agent skill was verified. We use Apple’s primary guidance rather than importing a native-app or third-party skill.

## Patterns and fallbacks

| Experience | Pattern | Fallback |
| --- | --- | --- |
| Hero / product narrative | Minimum viewport height minus header, fluid gutters, full visual canvas | Content grows; static flow on short screens |
| Scroll story | Bounded sticky stage, progress-linked transform; native scroll | Static image and narrative |
| Holographic cards | Pointer-position tilt, iridescence and specular reflection | Static foil surface on touch/reduced motion |
| Pagination | Stable controls, short entrance animation, focus and result count | Instant state change |

## Legacy motion demonstration

For complete creative references, explore the [flagship collection](19-website-examples.md). The Vela example below isolates scroll-linked product motion.

![Original Vela product story](example-04-product-story.png)

![Vela scroll-linked stage](example-04-product-story-scroll.png)

<details>
<summary>Watch the actual scroll sequence (optional motion)</summary>

![Vela actual browser scroll sequence](vela-scroll-preview.gif)

Captured from the reference implementation; not a performance measurement.

</details>

[Mobile preview](example-04-product-story-mobile.png) · [Holographic card interaction](example-catalogue-hologram.png)

## Implementation and verification

Use [premium web experience](../.agents/skills/premium-web-experience/SKILL.md) and [advanced motion](../.agents/skills/advanced-web-motion/SKILL.md); document [motion spec](../project/motion-spec.md). Animation is not automatically mandatory. Benchmark native CSS/WAAPI/scroll APIs versus a library when justified. [MDN scroll-driven animations](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll-driven_animations) is the technical reference.

[All chapters](README.md)
