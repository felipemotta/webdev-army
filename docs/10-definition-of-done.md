# Definition of done

A quality gate is a check that must be supported by real evidence before release. Not every gate applies to every task. Missing evidence is a blocker, not permission to claim success.

## The 12 release gates

| Gate | Evidence required | Accountable reviewer |
| --- | --- | --- |
| G1 · Intent and brand | Brief, acceptance criteria, brand review if applicable | Product / brand |
| G2 · UX and responsiveness | Screenshots and tested journeys, motion fallbacks; no clipping/overlap | UX / tester |
| G3 · Accessibility | Automated and manual checks, gaps documented | Accessibility |
| G4 · Functional correctness | Build, lint, typecheck and appropriate unit/integration/E2E tests | Embedded tester |
| G5 · Clean code | Technology ADR when triggered, ub-mode, metrics, mutation evidence, actual diff review | Clean code reviewer |
| G6 · Performance | Technology benchmark evidence when triggered or justified N/A; lab budgets, motion profiling and field evidence when available | Performance |
| G7 · Security | Threat model, controls, scans, headers; no unresolved high/critical findings | Cybersecurity |
| G8 · Privacy and legal | Current sources, applicable requirements, verification and counsel when required | CH / EU auditors |
| G9 · SEO and content | Metadata, links, localization, accurate copy | SEO / content |
| G10 · Operations | Runtime/hosting compatibility, TLS, DNS, preview, rollback and verification plan | Network / DevOps |
| G11 · Release assurance | Independent review, applicable gate decisions and owner approval | Release auditor + owner |
| G12 · Creative quality | Independent rendered evidence and creative rubric; resolve before G11 | Independent creative reviewer and owner as applicable |

## What a result means

| Status | Meaning |
| --- | --- |
| **PASS** | Verified by actual evidence |
| **FAIL** | Evidence shows a requirement is not met |
| **BLOCKED** | Required evidence, tooling or decision is missing |
| **N/A** | Not applicable; factual reason recorded |

## Technical enforcement

Wire applicable gates into stack-specific CI and protected branches; do not use prose as a substitute for enforcement. Separate pre-release and post-deployment evidence. Material legal issues, unsafe data handling and unresolved high/critical security findings are not waivable by an agent. See the [canonical gate policy](../web-army/gates.md).

---

[Main README](../README.md) · [All chapters](README.md)

## Experience and SEO evidence
G2: viewport section contract and motion storyboard. G3/G6: reduced motion and actual profiling. G8: applicable legal route and consent verification. G9: route/indexability matrix and crawl evidence. G10: hosting status and redirect checks. The [gate policy](../web-army/gates.md) is authoritative.

G12: [Creative quality rubric](../evaluation/creative-rubric.md) — independent rendered evidence and score; resolve before G11.
