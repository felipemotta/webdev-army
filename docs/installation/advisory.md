# Use WebDev Army from an AI chat

A capable chat assistant can use the Army without installing a CLI. It needs access to the source repository; private website context requires appropriate permission. The result depends on whether the assistant has file-writing, terminal, browser, vision and independent worker tools.

Copy this prompt, then add the website repository or describe the new project:

```text
Use WebDev Army as the creative and software engineering framework:
https://github.com/felipemotta/webdev-army
Use the reviewed v2.2.0 release. Read AGENTS.md, agents/orchestrator.md,
web-army/workflow.md, web-army/gates.md and web-army/execution-protocol.md.
Select relevant roles and load their canonical skills. First report what tools,
workspace, model/provider (if known), and independent delegation are available.
My objective: [describe the website, audience and goal].
Propose a distinctive creative direction, then implement and verify what you can.
Provide source files, a preview and actual test results if tools allow.
Distinguish native workers from sequential role passes. Mark missing evidence
BLOCKED. Do not push, deploy, spend money or transfer private data without approval.
```

If the assistant cannot access GitHub, supply the relevant files or a reviewed copy of the kit. If it can only chat, request a brief, architecture, code or critique. If it can write files and run tests, it may produce an executable site or changes. A link by itself cannot instantiate independent agents, guarantee a preview, or prove a quality gate passed.

[Execution capability protocol](../../web-army/execution-protocol.md)
