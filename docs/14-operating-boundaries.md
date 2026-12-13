# Operating boundaries and status

The army helps you deliver and review a website, but it does not take ownership away from you. Know which decisions need approval and what the execution tools can actually verify.

## What to expect

- This is a configuration and policy kit. Actual multi-agent execution, browser testing and permission isolation depend on the host environment.
- Website CI, deployment setup and companion-tool compatibility are project-specific and must be verified, not assumed.

## What needs approval

- No merge, push, production deployment, DNS changes, payments, external transfer of private data or legal sign-off without explicit owner authorization.
- Legal sources must be rechecked for the actual jurisdiction and project; use qualified counsel when required.
- This README describes the intended operating model, not a claim that a specific website has passed any quality gate.

---

[Main README](../README.md) · [All chapters](README.md)

## Execution and billing
The skeleton exporter prepares files but does not create a hosted repository or buy compute. Container build and model authentication require separate validation. Local inference avoids API fees only when the selected endpoint and model actually run locally. Direct chat is limited by tools. Follow [execution protocol](../web-army/execution-protocol.md).

## Context and integrations
Native MCP setup is optional. Secrets brokers, central MCP configuration generation, retrieval databases and automated learning are not bundled. The [context and integrations guides](context-integrations/README.md) explain setup, verification and governance; actual enforcement depends on the host and services.
