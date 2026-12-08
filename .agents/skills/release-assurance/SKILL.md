---
name: release-assurance
description: Independently verify evidence and produce a release decision without self-certification.
---


Read web-army/gates.md. Review the real diff, requirement/test mapping, build/test artifacts, screenshots, measured security/performance and legal evidence. Record pass/fail/blocked/N/A and justification per gate. Missing proof is blocked, not pass. Developer cannot approve own implementation. Keep acceptance evidence compact; no personal data. Unresolved high/critical security or material legal issues block launch. Document remaining risk, owner decisions, rollout and rollback. No merge, push or deploy without explicit permission. Do not call simulated review independent.

For new sites, major redesigns or material technology changes verify the technology ADR, hard-constraint screening, current source evidence, applicable prototype benchmarks or justified non-applicability, and actual runtime/hosting/fallback verification.
