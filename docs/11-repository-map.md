# Repository map

```text
webdev-army/
├── README.md                     # Visual guide and chapter links
├── AGENTS.md                     # Shared entry point
├── CLAUDE.md                     # Imports AGENTS.md
├── agents/                       # Canonical 16 roles + orchestrator
├── .claude/
│   ├── agents/                   # 16 Markdown adapters
│   └── skills/                   # 10 discovery wrappers
├── .codex/
│   ├── config.toml                # Default concurrency
│   └── agents/                   # 16 native TOML adapters
├── .agents/skills/               # 10 reusable skills
│   ├── ub-mode/                  # Original pinned Uncle Bob skill + license
│   ├── website-strategy/
│   ├── responsive-design/
│   ├── content-localization/
│   ├── clean-code-gates/
│   ├── embedded-testing/
│   ├── secure-web/
│   ├── legal-compliance/
│   ├── release-assurance/
│   └── technology-intelligence/  # Stack selection and benchmarking
│       ├── SKILL.md
│       └── references/           # Seven technology catalogues / protocols
├── web-army/
│   ├── VERSION                    # Installed kit version
│   ├── workflow.md               # Routing and lifecycle
│   ├── gates.md                  # Canonical quality policy
│   ├── sources.md                # Technical and legal source register
│   └── engine-comparison.md      # Cross-engine evaluation protocol
├── project/
│   ├── brief.md                  # Business intent and scope
│   ├── brand.md                  # Business-specific identity
│   ├── data-inventory.md         # Markets, vendors and processing
│   ├── technical-requirements.md  # Constraints, runtime and budgets
│   ├── experience-requirements.md # UI and motion expectations
│   ├── technology-decision-template.md # Weighted ADR and evidence
│   ├── adr-template.md           # Architecture decision record
│   ├── evidence-template.md      # Verification evidence format
│   └── start-prompt.md           # Session entry prompt
├── examples/                    # Three runnable references and prompts
├── scripts/
│   ├── install.py                # Non-overwriting kit installer
│   └── validate.py               # Optional kit structure validation
└── docs/
    ├── README.md                 # Documentation index and maintenance guide
    ├── 00-intro.md … 99-footer.md # Editable Markdown sections
    ├── responsive-layout.svg      # Responsive design illustration
    ├── motion-levels.svg          # Static animation guide
    ├── motion-preview.gif         # Optional short animated illustration
    ├── website-stack-examples.svg # Four visual website concepts
    └── example-*.png             # Actual reference-site screenshots
```

The existing `web-army/` internal directory name remains unchanged for compatibility. The public-facing project name is **WebDev Army**.

---

[Main README](../README.md) · [All chapters](README.md)
