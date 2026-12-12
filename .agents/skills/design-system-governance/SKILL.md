---
name: design-system-governance
description: "Separate visual identity, content, layout, and motion for maintainability."
---

# Design System Governance

Use semantic tokens for color/type/spacing/radius/motion, with project theme overrides; compose accessible primitives into sections. Avoid global selectors, magic numbers, duplicated variants and hidden state coupling. Content changes must not require animation logic edits; motion disabled must retain reading order and actions. Prefer existing stack conventions; proposed folders are guidance not forced migration. Require typed/validated boundaries where stack supports them, lifecycle cleanup, documented component APIs and tests for theme/locale/content changes. Record decisions and remove obsolete variants. Keep brand data in website project not reusable kit.
