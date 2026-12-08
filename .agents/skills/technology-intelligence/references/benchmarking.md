# Repeatable technology evaluation

## Plan before benchmarking
- Define representative journeys and equivalent scope, asset quality, content, semantics, interactions, error states and accessibility. Freeze versions/lockfiles and build settings. Compare the existing or simplest viable baseline against candidates. State what is not equivalent.
- Choose metrics and budgets before running. Use production builds, same machine/browser/device/network/cache profiles, same hosting region for server comparisons, and fixed synthetic inputs. Never send real customer data or test unauthorized production systems.
- Measure at least five comparable runs per profile when practical; report median and range, run count, outliers and limitations. Include cold/warm caches, throttled mobile, desktop and physical low-end device when available; label emulation accurately. Avoid comparing unrelated public demo scores.

## Evidence
| Dimension | Example measurement |
|---|---|
| Loading | LCP, TTFB, initial compressed JS/CSS and total bytes, requests |
| Interaction | Lab interaction latency / TBT proxy, real field INP p75 if available |
| Stability | CLS, layout shifts, font/image behavior |
| Motion | Frame-time distribution, dropped frames, long tasks, memory, input responsiveness; agreed project budgets |
| Server | p50/p95 latency, throughput, errors, resource use, cold starts, cost at expected load |
| Quality | Build/typecheck, behavior tests, accessibility, support matrix, dependency/license/security evidence |
| Lifecycle | Complexity, migration effort, support horizon, team skills and recurring cost |

CWV good targets at field p75: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1. Lab metrics are not field proof; Lighthouse TBT is not INP. For simple static pages default initial compressed JS <= 150 KiB and total initial transfer <= 1 MiB; adjust before testing with explicit rationale. Set motion budgets per device/refresh rate, not a universal FPS claim; document reduced-motion and fallback tests.

Record exact commands, commits, tool/browser versions, build config, environment, raw output path and date. Use tools as appropriate: Lighthouse, browser DevTools performance traces, Playwright, bundle analyzer, WebPageTest (only approved public/sanitized targets), local load-test tooling. Do not claim benchmark results if tooling is absent. Mark BLOCKED when required evidence is missing, or record justified non-applicability for low-risk decisions. Retest selected stack after implementation; never promote prototype scores as final site metrics.

Official starting points: https://developer.chrome.com/docs/lighthouse/ ; https://developer.chrome.com/docs/devtools/performance/ ; https://playwright.dev/docs/intro ; https://web.dev/articles/vitals .
