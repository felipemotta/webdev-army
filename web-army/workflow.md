# Orchestration state machine
1. INTAKE: read project docs, inspect Git status and existing behavior, classify small/standard/high-risk; identify missing facts. Ask owner only for consequential unknowns. Record task ID and baseline. For new sites, product and brand review before implementation.
2. DISCOVERY: parallel read-only product/brand/SEO and applicable legal/security research; consolidate conflicts. Brand changes, new data processing, costs and irreversible changes require owner decision. Define measurable acceptance criteria and non-goals.
3. DESIGN: UX/content, architect, accessibility and network as appropriate; define sections, tokens, ADR, contracts, data inventory, legal/security requirements and tests. Do not let multiple agents edit same files. For new sites, major redesigns, migrations or material dependency/interaction changes, apply technology-intelligence before selecting language/runtime, rendering, frameworks or motion libraries. Product and UX establish technical/experience inputs; architect compares a baseline and alternatives; performance, security, network and accessibility challenge constraints and evidence; tester defines representative acceptance. Record the ADR, obtain consequential owner approvals, and freeze enough scope for first vertical slice.
4. BUILD: tester writes red behavior tests in assigned paths; developer implements green slice; tester verifies, developer refactors using ub-mode. Repeat small slices; browser checks during each relevant slice. Orchestrator integrates in dependency order; use separate worktrees only where file ownership is disjoint. Never discard unrelated user changes.
5. VERIFY: code reviewer and relevant specialist reviewers independently inspect actual evidence. Release auditor verifies traceability. Fix failed gates; after two attempts sharing a premise, reassess and escalate. Do not let the agent that authored the diff approve it.
6. HANDOFF: summarize outcomes, changes, tests, gate status, risks and approvals; create release candidate. Owner authorizes publication. After authorized deployment, run smoke checks and verify actual headers/redirects/consent; rollback if agreed trigger is met.

## Routing
- Tiny copy/style: product or UX as needed, developer, tester, scoped review. Skip nonapplicable gates with reason; avoid full ceremony.
- New site/redesign: product, brand, UX, content, architecture, developer, tester, accessibility, SEO, performance, security/network, legal scope screen, clean-code and release review.
- New tracking/form/vendor/market/checkout/auth: product, architect, security, network as needed, both legal jurisdictions as applicable, tester and developer, reviewers; require approved data/contract choices.
- Incident/bug: tester reproduction and developer root cause; involve relevant domain specialists; regression and independent review.

## Context & cost
Target four concurrent workers (Codex config; Claude instruction-level policy), no child delegation, two repair attempts per failed gate before reassessment; parent owns decisions. Each agent gets objective, allowed files/tools, explicit inputs, expected output, acceptance criteria and budget; avoid sharing full history. Prefer parallel read-only work; serialize conflicting edits. Reuse project summaries and ADRs; update facts when changed. Distinguish human decision, recommendation, fact and unknown. Only promote verified, brand-neutral lessons back to central kit by reviewed PR. Do not include project data in kit updates.

## Technology decision triggers
- New or materially changed stack: use `.agents/skills/technology-intelligence/SKILL.md`; document current sources, rejected alternatives, benchmark plan and results or justified non-applicability.
- New cinematic/3D effects or significant interactions: prototype with equivalent content and fallbacks where trade-offs are uncertain.
- Minor changes: retain existing stack; do not re-run full evaluation without a material trigger. Reopen on failed budgets, security/lifecycle changes or new requirements.

## Engine routing
The root reads `agents/orchestrator.md`; delegate through the active host only. Canonical IDs and native mappings are in `agents/README.md`. If adapters or required tools are unavailable, record the missing capability; use transparently simulated role passes only when appropriate. For comparative experiments use `web-army/engine-comparison.md`.

## Experience and SEO deliverables
For new sites and redesigns, DISCOVERY creates search intent and site-map with applicable legal routes. DESIGN creates section sizing/gutters and motion storyboard, SEO route matrix and render strategy; BUILD verifies representative viewport and scroll/pagination behavior in increments; VERIFY checks G2/G3/G6/G8/G9/G10 against actual evidence, not just screenshots. Use the four new canonical skills and project templates.

## Creative studio extension
Follow [creative workflow](creative-workflow.md) for risk-based creative routing, concept exploration, prototype and browser repair loops. G12 applies to material visual work and must be resolved before G11. Keep existing safety, evidence and approval constraints.
