# Execution capability protocol

The Army defines the work, not the model or execution infrastructure. Before implementation, identify and report actual capabilities. Do not invent an execution result.

| Capability | What to verify |
| --- | --- |
| Repository | Read the canonical roles, skills and project context; identify writable workspace and Git baseline |
| Engine | Identify host and version; confirm native discovery of the relevant specialist IDs |
| Model | Record provider/model and billing mode when known; never infer credentials or prices |
| Tools | Confirm actual file writes, shell, browser, screenshot/vision and testing where relevant |
| Independence | Launch distinct workers and observe their results; sequential simulation is not independent assurance |
| Permissions | Review allowed paths, external network, dependencies, secret handling and owner approvals |

Use one of these profiles:
- **Native delegation:** real independent workers, scoped permissions, actual verification.
- **Tool-enabled sequential:** a single agent performs scoped role passes, writes code and runs tools; report independent reviews BLOCKED if required.
- **Advisory:** no execution tools; produce recommendations, code or a proposed artifact and identify missing evidence. Do not call this a verified implementation.

For local inference choose an explicitly local model, avoid cloud fallback, minimize concurrency (start with one worker at a time), and check tool calling/context/vision on a small task. Network-dependent research and legal verification can be BLOCKED offline. No API fees does not mean no hardware, electricity or cloud workspace cost. Do not use paid services or switch providers without approval.

OpenCode V2 uses `.opencode/agents/` and `opencode.json`; the primary `army` agent reads the same canonical instructions. Specialist IDs match the underscore names in `agents/`. Verify discovery and permissions with an actual read-only smoke run before relying on native independence. The existing Codex/Claude policies, gates and permissions remain in force.
