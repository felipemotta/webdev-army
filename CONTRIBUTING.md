# Contributing to WebDev Army

Thank you for helping improve the kit. The goal is to make high-quality website development easier without compromising creative freedom, maintainability or trust.

[Main README](README.md) · [Documentation](docs/README.md)

## What makes a useful contribution?

| Area | Examples |
| --- | --- |
| Documentation | Clearer instructions, a missing example, a corrected link |
| Agent intelligence | Better role boundaries, less repeated context, measurable acceptance criteria |
| Creative experience | Original reference websites, reusable motion patterns, accessible interactions |
| Engineering | Stronger tests, maintainable components, security or performance improvements |

For substantial changes, open an [issue](https://github.com/felipemotta/webdev-army/issues) first. Describe the problem, expected outcome, trade-offs and how success can be verified.

## Make and submit a change

1. Fork the repository and clone your fork.
2. Create a branch: `git switch -c docs/clearer-setup` (choose a name appropriate to your change).
3. Keep the change focused. Update relevant documentation and tests together.
4. Run the checks below, review `git diff`, and commit with a clear message.
5. Push your branch to your fork and open a pull request against `main`.

## Where to make changes

- `agents/`: shared specialist instructions. Update both platform adapters when role discovery changes.
- `.agents/skills/`: reusable skills. Keep Claude wrappers aligned with the canonical skill.
- `web-army/`: orchestration, quality gates, registry and shared policies.
- `creative-library/` and `examples/`: reusable behavior and reference implementations.
- `docs/`: human-facing guidance. Lead with the purpose, then steps and technical detail.

See the [repository map](docs/11-repository-map.md). Do not edit the pinned upstream `ub-mode` files unless explicitly proposing a reviewed upstream update. Keep brand-specific facts in the website project, not the reusable kit.

## Verify your work

From the repository root (Python 3.11+):

```bash
python scripts/validate.py
```

If motion components changed, use Node.js 18+:

```bash
node --test creative-library/tests/motion.test.mjs
```

For visual changes, include real desktop/mobile screenshots, interaction checks and reduced-motion evidence. For agent changes, report actual native discovery and execution if tested; never describe simulated roles as independent agents. For website code, follow the [delivery workflow](docs/04-delivery-workflow.md) and [applicable quality gates](docs/10-definition-of-done.md). A passing structural validator does not prove that a website is production-ready.

## What to include in a pull request

- Problem and intended outcome.
- What changed and why.
- Checks run, actual results and evidence.
- Known limitations, risks and follow-up work.

Never include credentials, private business context, customer data or copied assets without permission. Document asset provenance. Report security-sensitive issues responsibly; do not post exploitable details or secrets in a public issue.

## Licensing and releases

The upstream ub-mode skill retains its [MIT license](.agents/skills/ub-mode/LICENSE). The repository does not currently specify an overall license. Do not assume permission to redistribute the kit or third-party assets; clarify contribution and reuse terms with the maintainer before submitting substantial material. This guide does not create a license or change existing rights.

Maintainers review and approve changes, update version metadata and the [changelog](CHANGELOG.md), then tag and publish releases. Contributors should not create release tags or deploy on behalf of the maintainer.
