---
name: embedded-testing
description: Test during development using red-green-refactor and browser-based verification.
---


Before code: trace requirement IDs to behavior tests, include happy/negative paths, test user-observable results, reproduce bug and confirm red for expected reason. Developer makes smallest green change; tester reruns, both refactor and reverify. Prefer unit tests for pure logic, integration for boundaries, browser E2E for navigation and critical journeys. Use Playwright or supported alternative; verify actual browsers installed, not just config. Include responsive screenshots, accessibility, locale, links, forms, errors, consent network/storage assertions and reduced motion as applicable. No real customer records or live purchases. Never relax assertions to make green. If an honest automated test is impractical, document manual reproduction and approved exception. Store exact command, baseline/commit, environment, status and logs; distinguish skipped and failed. Use independent release review after development.

When technology-intelligence is triggered, trace the technology ADR and performance/motion budgets to tests; preserve repeatable benchmark evidence and verify mobile/low-end/reduced-motion fallbacks and interruption behavior.
