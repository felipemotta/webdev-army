# Execution integration status — v2.2.0

The release adds configuration and scripts, not a hosted service or a custom AI runtime.

| Capability | Status / next check |
| --- | --- |
| Skeleton exporter and attach installer | Run locally on a reviewed checkout; verify no overwrites and inspect generated project |
| OpenCode V2 adapters and permissions | Static checks; verify primary/child discovery and real permission behavior with installed V2 |
| Codex and Claude Code | Existing adapters; smoke-test actual native workers and authentication |
| Docker and Codespaces | Configuration supplied; build image and open a real workspace to verify tools and port forwarding |
| Ollama | Configuration guide supplied; test chosen model, tool calling, local endpoint, and no paid fallback |
| Direct LLM | Capability protocol supplied; actual tools depend on assistant |
| Browser verification | Chromium installed by container build; run website-specific tests, no automatic quality pass |
| Context and integrations | Contract and guides supplied; actual MCP connection, vault isolation and retrieval services must be configured and tested separately |

## First real smoke test

1. Export a fresh skeleton and run `python scripts/army.py doctor`.
2. Open one native and one container/cloud workspace. Confirm non-root user, Python, Node, Git and Chromium; test private preview forwarding.
3. Install/authenticate your selected engine with approved access. Ask the orchestrator to launch the architect and tester as distinct read-only workers. Verify both report actual canonical paths and results. Check the model/provider and permission behavior; no simulated pass counts as independence.
4. Use a tiny fictional static website brief. Generate files, run its build and browser checks, and request independent review with no publication. Record exact tools, commands, versions, native/simulated status, results and billing when known.
5. For local AI repeat with an explicitly local model, one worker at a time. Verify no paid provider is selected or invoked. Test visual review separately with a compatible vision model.

These steps are acceptance checks, not claims that live integration already passed. Existing flagship browser evidence remains separate: [creative collection verification](../flagship/VERIFICATION.md).
