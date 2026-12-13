# Specialist roles and native adapters

The orchestrator leads the team and selects only the specialists needed for each task. This folder is the single source of role instructions. Codex and Claude Code discover the same specialists using different native IDs.

## Where to make changes

Edit the shared role files here, not duplicated instructions in platform adapters. The root session uses [orchestrator.md](orchestrator.md). Keep both native adapters aligned when discovery changes.

## Specialist mapping

| Shared role | Codex native ID | Claude Code native ID |
| --- | --- | --- |
| [Accessibility](accessibility.md) | `accessibility` | `accessibility` |
| [Brand Manager](brand_manager.md) | `brand_manager` | `brand-manager` |
| [Clean Code Reviewer](clean_code_reviewer.md) | `clean_code_reviewer` | `clean-code-reviewer` |
| [Content Localization](content_localization.md) | `content_localization` | `content-localization` |
| [Creative Developer](creative_developer.md) | `creative_developer` | `creative-developer` |
| [Creative Director](creative_director.md) | `creative_director` | `creative-director` |
| [Cybersecurity](cybersecurity.md) | `cybersecurity` | `cybersecurity` |
| [Developer](developer.md) | `developer` | `developer` |
| [Embedded Tester](embedded_tester.md) | `embedded_tester` | `embedded-tester` |
| [Eu Legal Auditor](eu_legal_auditor.md) | `eu_legal_auditor` | `eu-legal-auditor` |
| [Growth Seo](growth_seo.md) | `growth_seo` | `growth-seo` |
| [Motion Designer](motion_designer.md) | `motion_designer` | `motion-designer` |
| [Network Devops](network_devops.md) | `network_devops` | `network-devops` |
| [Performance](performance.md) | `performance` | `performance` |
| [Product Manager](product_manager.md) | `product_manager` | `product-manager` |
| [Release Auditor](release_auditor.md) | `release_auditor` | `release-auditor` |
| [Software Architect](software_architect.md) | `software_architect` | `software-architect` |
| [Swiss Legal Auditor](swiss_legal_auditor.md) | `swiss_legal_auditor` | `swiss-legal-auditor` |
| [Ux Ui Designer](ux_ui_designer.md) | `ux_ui_designer` | `ux-ui-designer` |

## Technical note

Adapters point to the shared role file; they do not automatically import it. Confirm actual native discovery before relying on independent review.

[Role responsibilities](../docs/03-agents.md) · [Platform integration](../docs/17-platform-independence.md)

## OpenCode V2
The 19 specialist IDs match the canonical underscore file names in this table. `.opencode/agents/army.md` is the primary coordinator; all others are child specialists. The adapters reference the same canonical role and skills. Check actual discovery and permissions using [execution setup](https://github.com/felipemotta/webdev-army/tree/v2.2.0/docs/installation) in the core repository; the execution policy is also copied into website projects.
