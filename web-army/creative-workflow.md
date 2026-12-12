# Creative studio workflow (2.0)
This policy extends the existing state machine; existing security, legal, clean-code, permission and release requirements remain mandatory.

| Task | Active roles (smallest useful set) | Creative evidence |
|---|---|---|
| Copy, defect, maintenance | Developer/tester; UX or domain reviewer as needed | Preserve direction; targeted regression; G12 N/A with reason unless visual change |
| Material visual refinement | UX/creative director as needed, developer/tester, independent reviewer | Approved concept delta; actual views; G12 |
| New site / redesign | Product/brand, creative director, UX, architect; motion designer and creative developer when justified; tester and applicable assurance | Full G12; applicable G1–G11 |
| Complex motion / 3D | Motion designer, architect, creative developer, tester/performance, independent vision reviewer | Prototype, fallback, actual motion and performance evidence |

1. Intake: classify risk and creative profile. Reuse current approved ADR, brand and tokens where unchanged. Record budget, baseline, no-goals and test plan.
2. Discovery: reference analysis + brand intent. Compare three distinct directions for major redesign; do not default to generic visual template. Owner approves consequential brand choices; no implied authorization to buy assets or install tools.
3. Design: record selected creative thesis, asset manifest, visual acceptance anchors, section contracts and motion storyboard. Choose lightest viable profile (reference-stacks.md). Prototype the riskiest vertical slice; review before scaling.
4. Build: reuse registry primitives where applicable; developer owns content/routes/components, creative developer owns assigned motion/effects; one writer per path. Tester joins before build. Keep content and accessible navigation independent of effects.
5. Verify: render actual pages; independent vision-capable reviewer evaluates G12, tester verifies motion/fallbacks, performance reviews budgets, auditor verifies all gates. Repair specific regions, rerun affected tests; two attempts per premise then reassess. Missing vision/browser tools = BLOCKED where required.
6. Handoff: actual evidence and remaining risks; owner authorizes launch. Do not conflate visual score with release readiness.

## Task packet
Objective | baseline | risk/profile | paths read/write | approved decisions | relevant skill IDs | acceptance | output format | budget (time/tokens if available) | stop condition. Use compact deltas, not entire history. Keep four-worker target, no child delegation. Record actual cost/time/repair metrics in project/evidence. Do not claim native execution when simulated.
