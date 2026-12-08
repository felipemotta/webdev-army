# Runnable website examples

[Main README](../README.md) · [All chapters](README.md)

These are fictional reference implementations authored for this kit, with the corresponding task prompts as briefs. They use native HTML, CSS and JavaScript to keep the examples small and runnable offline. A more demanding project may justify another stack. They are not production sites, native agent execution results, or performance benchmarks.

## 01 · Forma Studio

![Forma Studio desktop](example-01-studio.png)

**Intent:** A premium creative studio that turns visitors into potential clients. Sections: hero, selected work, approach and contact. Sticky navigation, mobile menu and gentle scroll reveals.

[Implementation prompt](../examples/01-studio/PROMPT.md) · [HTML source](../examples/01-studio/index.html) · [Mobile screenshot](example-01-studio-mobile.png)

## 02 · Still Objects

![Still Objects desktop](example-02-catalogue.png)

**Intent:** A browsable lifestyle product collection. Single-page experience with category filters, search, 15 fictional products and six products per page. The catalogue displays results, disables boundary buttons, and resets pagination when filters change.

![Actual catalogue pagination](example-catalogue-pagination.png)

[Implementation prompt](../examples/02-catalogue/PROMPT.md) · [HTML source](../examples/02-catalogue/index.html) · [Mobile screenshot](example-02-catalogue-mobile.png)

## 03 · Nocturne

![Nocturne desktop](example-03-artist.png)

**Intent:** A cinematic artist site with release, live concepts and about sections. Layered abstract art, ambient CSS animations, scroll reveals, reduced-motion support and a dark visual language. No audio or ticket integrations.

[Implementation prompt](../examples/03-artist/PROMPT.md) · [HTML source](../examples/03-artist/index.html) · [Mobile screenshot](example-03-artist-mobile.png)

## Run locally

Clone or download the repository. Open `examples/01-studio/index.html`, `examples/02-catalogue/index.html` or `examples/03-artist/index.html` in a browser. Preserve `examples/shared.css` and `examples/shared.js` alongside the example folders. No installation or build is needed. You may also use a local static server if your browser restricts local files. The main repository does not require Python or GitHub Actions to display these examples.

## Reproduce with your agent army

1. Install the kit in a separate empty website repository, or copy its shared instructions and platform adapters there. Do not use these example implementations as the starting code for a from-scratch comparison.
2. Open Codex or Claude Code at the website repository root. Paste the example's `PROMPT.md` and instruct the orchestrator to apply the shared agent standards.
3. Let the orchestrator select the specialists and technology based on the requirements, then request test and review evidence.
4. For a controlled comparison, use the same prompt, baseline, budget and acceptance criteria with the other engine. See the [engine comparison protocol](18-engine-comparison.md).

## Verification status

The included reference implementations were rendered in Chromium with their local CSS and JavaScript inlined in a test harness (direct file and localhost navigation was blocked by the test environment). The harness checked no horizontal overflow at widths 320, 375, 768, 1024 and 1440 px, mobile menu opening and Escape dismissal, catalogue pagination including last page, category filters, combined search, empty state, and no JavaScript page errors. Screenshots were captured with reduced motion enabled. This is a limited smoke test, not a full accessibility, security, performance or ub-mode audit. Native file loading, animation quality in motion, cross-browser behavior and native multi-agent execution still require validation.

The examples are intentionally small; they do not bypass the army's normal quality gates for actual website releases.
