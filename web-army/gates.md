# Definition of done / release gates
| ID | Gate | Evidence | Owner |
|---|---|---|---|
| G1 | Intent and brand | approved brief or unchanged scope, acceptance criteria, brand critique when applicable | Product/brand |
| G2 | UX and responsiveness | viewport-aware section contract, motion storyboard and spec, responsive/reduced-motion fallbacks, screenshots across target widths, no clipping/overlap, navigation and critical journeys | UX/tester |
| G3 | Accessibility | WCAG 2.2 AA target, automated + manual keyboard/reflow/focus/contrast evidence, gaps listed | Accessibility |
| G4 | Functional correctness | red-green evidence where appropriate, unit/integration/E2E, build, typecheck, lint | Embedded tester |
| G5 | Code quality | approved technology/dependency ADR when triggered, ub-mode, CRAP <10, duplication <0.8, mutation survivors resolved, actual diff review; documented alternatives if approved | Clean code reviewer |
| G6 | Performance | technology benchmark evidence when triggered (or justified non-applicability), lab budgets, motion profiling (scroll, pagination, reduced-motion/low-end) as applicable, field p75 when data exists; label lack of field data; no critical regressions | Performance |
| G7 | Security | threat model, applicable ASVS controls, dependency lifecycle/license/security review, scans, no unresolved high/critical issues, actual header checks | Security |
| G8 | Privacy/legal | applicability, current primary sources, requirements traceability and legal route/notice matrix, actual consent/network tests where needed, counsel review where required | CH/EU auditors |
| G9 | SEO/content | route/indexability matrix, crawlable HTML links and status, metadata/canonical/hreflang/schema as applicable, robots and XML sitemap alignment, mobile parity, SEO evidence and post-launch plan; no placeholder production copy | SEO/content |
| G10 | Operations | runtime/hosting compatibility, hosting capability, DNS/TLS plan, minimal privileges, rollback, preview checks and post-deploy verification plan | Network/DevOps |
| G11 | Independent release | technology ADR and evidence when triggered; all applicable gates pass or documented allowable exceptions; owner explicitly approves launch | Release auditor + owner |

Status: PASS, FAIL, BLOCKED, N/A. N/A must explain factual reason. Missing tooling/evidence is BLOCKED, never PASS. Unresolved high/critical security, material legal issues or unsafe data handling cannot be waived by an agent. An owner may approve documented quality deviations for low-risk cases with compensating controls and follow-up. Separate pre-release evidence from post-deployment checks that cannot yet be run. Actual production verification remains outstanding until authorized deployment. CI is stack-specific: wire these gates into required status checks; protect main; require human approval for production environments; avoid relying on agent text as enforcement.

## G12 — Creative quality
For new sites, redesigns and material visual changes apply `evaluation/creative-rubric.md`: actual rendered evidence, approved direction, motion states and fallbacks, independent visual review and evidence-backed score. G12 PASS requires the rubric threshold and no unresolved material visual defect. Missing required evidence is BLOCKED. Unchanged visual behavior may be N/A with reason. Resolve G12 before G11; it never overrides any other gate. Owner approval remains mandatory for consequential creative choices.
