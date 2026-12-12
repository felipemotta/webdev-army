# Creative primitive library
Native browser ES modules; no runtime package dependency. Reuse behavior, not visual styling. Registry entries are starter primitives, not certified production components. Read each contract, test in the target stack and review G2/G3/G6/G12.

- Run `node --test creative-library/tests/motion.test.mjs` (Node 18+).
- Serve repository root with an approved local static server, e.g. `python -m http.server 8080 --bind 127.0.0.1`, then open `http://127.0.0.1:8080/creative-library/demo/`.
- Optional browser checks: from a project with Playwright already approved and installed, adapt `creative-library/tests/browser-checks.md`. No browser tools are installed by this kit.

Three composable controllers: bounded scroll progress, pointer tilt, and reveal. Keep semantic content visible without JS; use CSS tokens and static/reduced-motion fallbacks. All controllers return a cleanup function. The demo uses original CSS/SVG illustration, not licensed photography or a full production flagship.
