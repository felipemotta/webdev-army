# Decision criteria and benchmarks

When several technologies could work, compare them fairly. First eliminate options that cannot meet mandatory requirements. Then score the remaining choices and measure prototypes where the difference matters.

Mandatory functionality, security, accessibility, legal, hosting, license and budget constraints are screened first. A high weighted score cannot compensate for failing a hard requirement. Unknown mandatory constraints block the choice.

## Compare viable alternatives

| Criterion | Default weight | Relative priority |
| --- | ---: | --- |
| Runtime performance | 25% | █████ |
| Functional suitability | 20% | ████ |
| UI and animation capabilities | 15% | ███ |
| Maintainability and clean code | 15% | ███ |
| Security | 10% | ██ |
| Accessibility and SEO | 5% | █ |
| Hosting and operating costs | 5% | █ |
| Ecosystem and maturity | 5% | █ |

Weights can be changed by the owner before evaluation. Score viable candidates from 1–5 using evidence; weighted score = sum(weight × score / 5). Unknown scores are not assumed. Compare at least one genuine alternative with the existing stack or no-new-framework baseline, or explain why no alternative is viable.

## Measure uncertain trade-offs

**Benchmark when uncertainty is material:** compare equivalent production prototypes with identical content, assets, interactions and accessibility; record versions, commands, device/network profiles, cold/warm cache and repeated runs. Measure transfer and JS/CSS size, lab loading and stability, motion frame times and server p95 when applicable. Distinguish lab proxies from field Core Web Vitals. No fabricated results. See [benchmark protocol](../.agents/skills/technology-intelligence/references/benchmarking.md).

## Record the decision

Before committing to a consequential technology choice, use the [technology decision template](../project/technology-decision-template.md) to record the selected stack, rejected alternatives, current official references, compatibility, licenses, support/EOL, vulnerabilities, evidence and rollback plan. Revisit the ADR only when requirements, budgets, security, lifecycle or evidence change. The applicable quality gates incorporate this verification.

---

[Main README](../README.md) · [All chapters](README.md) · [Technology overview](07a-technology-overview.md)
