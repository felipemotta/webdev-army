# Upgrade verification — 1.1.0

This is a historical record of the version 1.1.0 legacy examples. It explains what was actually tested and what remained unverified at that time. For the later flagship collection, see the [separate verification record](flagship/VERIFICATION.md).

## Scope
- Local Chromium smoke test, using actual HTML, CSS, JS and SVG with local assets inlined in a harness. Browser navigation to localhost and external test domains was blocked by environment policy; no real HTTP response, cache, header, link navigation or production indexing verification is claimed. The static file/link audit is separate.
- 36 layout cases: four websites at 320×568, 375×667, 390×844, 430×932, 768×1024, 1024×768, 1440×900, 1920×1080 and 844×390. Document horizontal overflow checks passed. Captured desktop/mobile screenshots; Vela's desktop and portrait hero reviewed visually. This is not a complete visual or accessibility audit.
- Verified Vela rotation values change with scroll and return on reverse scroll, static reduced-motion stage; catalogue pointer hover and reset, page 2 and final page, search and no-results; mobile menu and Escape; legal and sitemap pages rendered with noindex; no JavaScript page errors observed in the smoke test. No production requests or tracking are included in demo code.
- Structural validator checks role configurations, skill wrappers, upstream ub-mode integrity, version and Markdown links. A static HTML link and anchor audit checks demo pages and local assets.

## Still required
Actual file/server navigation, real mobile devices, Firefox/WebKit, full accessibility/zoom/keyboard, consent/network verification for real sites, full ub-mode quality gates, motion performance profiling, SEO crawl/indexing, production legal review and actual native Codex/Claude delegation. No native multi-agent run or Apple-quality equivalence is claimed. Demo content is fictional, not production-ready.
