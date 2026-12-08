---
name: technology-intelligence
description: Select and verify programming languages, rendering, frontend/backend/UI frameworks and animation technologies against business requirements, measurable performance, accessibility, security and lifecycle costs. Use for new sites, major redesigns, migrations and material dependency or interaction changes.
---

# Technology & Framework Intelligence

## Trigger and inputs
Read `project/brief.md`, `project/brand.md`, `project/data-inventory.md`, `project/technical-requirements.md`, `project/experience-requirements.md`, existing code/lockfiles, hosting constraints, current ADRs and the task contract. For small changes, reuse the approved stack; reassess only affected decisions. Do not migrate merely because a newer technology exists. Identify missing hard requirements before selecting tools.

## Decision protocol
1. Product defines required journeys, business metrics, market, budget and lifecycle. UX specifies sections, desired look, interaction/motion complexity, accessibility, low-end/mobile fallbacks and visual acceptance criteria. Separate needs from technology preferences.
2. Architect lists a no-new-framework/existing-stack baseline and at least one genuinely viable alternative for consequential decisions, or explains why only one is viable. Compare language/runtime, rendering, UI/component and motion layer independently. Prefer static HTML and progressive enhancement where sufficient; add client/server complexity only for demonstrated needs. Never assume language popularity or microbenchmarks imply faster user journeys.
3. Verify current official docs for versions, maintenance/EOL, browser/runtime/hosting compatibility, license and redistribution terms, dependencies, advisories and upgrade paths. Record source URLs, access dates, exact versions or commits and uncertainty. Catalogues in references are starting points, not current certification or an allowlist. Do not execute third-party install scripts or transmit private data without authorization.
4. Screen mandatory functionality, accessibility, legal/privacy, security, hosting, license and approved budget. Reject noncompliant options rather than compensating with a high weighted score. Mark unknown mandatory constraints BLOCKED until resolved. For viable options, score 1–5 with evidence (1 poor, 3 adequate, 5 strong); weighted score = sum(weight × score / 5), 0–100. Default weights below; owner may change priorities before scoring. Do not invent measurements or score unknowns as neutral: mark unknown and withhold final ranking until material evidence is available.
5. Benchmark representative prototypes for high-impact uncertain trade-offs, especially animation-heavy or interactive features. Compare equivalent optimized production builds with same assets, semantics and journeys, include lower-end mobile, reduced motion, cold/warm cache and repeatable profiles. Use `references/benchmarking.md`. For low-risk decisions, document why existing evidence or a simpler baseline suffices. Do not create throwaway infrastructure without approval.
6. Architect records decision in a project ADR using `project/technology-decision-template.md`. Performance, UX, security and network reviewers challenge evidence, tester defines verifiable acceptance, orchestrator consolidates and seeks owner approval for consequential choices (migration, cost, data flow, lock-in, new runtime). Developer implements approved stack only. Reopen decision for failed budgets, new requirements, lifecycle/security changes or demonstrably better alternatives.
7. Preserve pinned versions, build/test commands, budget checks, fallbacks and migration/rollback plan. Gate results must reflect actual evidence. Do not declare independent reviews or measured performance without execution.

| Criterion | Default weight |
|---|---:|
| Runtime performance (browser and server as applicable) | 25 |
| Functional suitability | 20 |
| UI and motion capabilities | 15 |
| Maintainability and clean code | 15 |
| Security beyond mandatory baseline | 10 |
| Accessibility and SEO beyond mandatory baseline | 5 |
| Hosting and operating costs | 5 |
| Ecosystem and maturity | 5 |

## Reference catalogue (load selectively)
- [Programming languages](references/programming-languages.md)
- [Frontend frameworks](references/frontend-frameworks.md)
- [Backend frameworks](references/backend-frameworks.md)
- [UI frameworks](references/ui-frameworks.md)
- [Animation libraries](references/animation-libraries.md)
- [Rendering strategies](references/rendering-strategies.md)
- [Benchmarking](references/benchmarking.md)

Apply ub-mode, responsive-design, embedded-testing, secure-web and release-assurance in their respective scopes. G2/G3/G5/G6/G7/G10/G11 cover selection and verification; no extra release gate is required. 
