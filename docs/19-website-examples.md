# Runnable website examples

[Main README](../README.md) · [All chapters](README.md)

These are fictional reference implementations authored for this kit, with the corresponding task prompts as briefs. They use native HTML, CSS and JavaScript to keep the examples small and runnable offline. A more demanding project may justify another stack. They are not production sites, native agent execution results, or performance benchmarks.

## 01 · Forma Studio

![Forma Studio desktop](example-01-studio.png)

**Intent:** A premium creative studio that turns visitors into potential clients. Sections: hero, selected work, approach and contact. Sticky navigation, mobile menu and gentle scroll reveals, viewport-aware hero and legal footer.

[Implementation prompt](../examples/01-studio/PROMPT.md) · [HTML source](../examples/01-studio/index.html) · [Mobile screenshot](example-01-studio-mobile.png)

## 02 · Still Objects

![Still Objects desktop](example-02-catalogue.png)

**Intent:** A browsable lifestyle product collection. Single-page experience with category filters, search, 15 fictional products and six products per page. The catalogue displays results, disables boundary buttons, and resets pagination when filters change. Pointer-responsive holographic surfaces and short page animations demonstrate optional enhanced motion.

![Actual catalogue pagination](example-catalogue-pagination.png)

[Implementation prompt](../examples/02-catalogue/PROMPT.md) · [HTML source](../examples/02-catalogue/index.html) · [Mobile screenshot](example-02-catalogue-mobile.png)

## 03 · Nocturne

![Nocturne desktop](example-03-artist.png)

**Intent:** A cinematic artist site with release, live concepts and about sections. Layered abstract art, ambient CSS animations, scroll reveals, reduced-motion support and a dark visual language. No audio or ticket integrations.

[Implementation prompt](../examples/03-artist/PROMPT.md) · [HTML source](../examples/03-artist/index.html) · [Mobile screenshot](example-03-artist-mobile.png)

## 04 · Vela

![Vela desktop](example-04-product-story.png)

**Intent:** An original product concept with a viewport-height hero, native-scroll sticky stage and progress-linked product transform, three narrative chapters and short-landscape/reduced-motion fallback.

![Scroll stage](example-04-product-story-scroll.png)

[Prompt](../examples/04-product-story/PROMPT.md) · [Source](../examples/04-product-story/index.html) · [Mobile](example-04-product-story-mobile.png)

All four examples link a grouped legal footer and [HTML site map](../examples/site-map.html). [Holographic catalogue preview](example-catalogue-hologram.png). For production, see [SEO templates](../examples/seo-templates/README.md).

## Run locally

Clone or download the repository. Open `examples/01-studio/index.html`, `examples/02-catalogue/index.html` `examples/03-artist/index.html` or `examples/04-product-story/index.html` in a browser. Preserve `examples/shared.css` and `examples/shared.js` alongside the example folders. No installation or build is needed. You may also use a local static server if your browser restricts local files. The main repository does not require Python or GitHub Actions to display these examples.

## Reproduce with your agent army

1. Install the kit in a separate empty website repository, or copy its shared instructions and platform adapters there. Do not use these example implementations as the starting code for a from-scratch comparison.
2. Open Codex or Claude Code at the website repository root. Paste the example's `PROMPT.md` and instruct the orchestrator to apply the shared agent standards.
3. Let the orchestrator select the specialists and technology based on the requirements, then request test and review evidence.
4. For a controlled comparison, use the same prompt, baseline, budget and acceptance criteria with the other engine. See the [engine comparison protocol](18-engine-comparison.md).

## Verification status
See [upgrade verification](22-upgrade-verification.md) for the actual checks, scope and remaining work. Reference implementations are not native multi-agent execution results or production-ready websites.
