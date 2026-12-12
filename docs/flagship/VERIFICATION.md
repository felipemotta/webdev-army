# Creative collection verification

This record describes the actual Chromium smoke tests performed for the flagship websites. It is not a full production, accessibility or performance certification.

## Test environment

Actual Chromium rendering in an isolated Playwright `set_content` harness, with the website's HTML, CSS, JS and WebP assets inlined (direct URL navigation is blocked in this environment). Lazy loading was disabled in the harness to verify asset decoding. Desktop and mobile screenshots are from the running implementations.

## Checks that passed

- 20 viewport cases passed: four sites at 320×568, 390×844, 768×1024, 1440×900 and 1920×1080. No document-level horizontal overflow, image decoding failures or JS page errors in the tested cases.
- Functional smoke checks: Monolith project selection; Phase frequency update and positive scroll progress; Afterlight chapter expansion; Signal density update and pause toggle. Four reduced-motion mobile checks passed, including paused-by-default Signal.
## Still to verify

Real URL/file navigation, browser history, cross-browser and device testing, comprehensive accessibility and performance profiling, native agent runs and independent G12 scoring remain unverified. No award equivalence or production-readiness claim.
