# Context engineering

[Context & integrations](README.md)

## What and why

Context engineering is the deliberate selection of information and tools an AI needs to complete a task. Good context is accurate, relevant, current and small enough for the chosen model. It can reduce wasted tokens and improve the quality of decisions, but results must be measured.

## How the Army should prepare a task

1. Load the mandatory instructions directly: root contract, assigned role, applicable skills and quality gates. Do not rely on probabilistic retrieval for these rules.
2. Define the task, acceptance criteria, allowed paths and tool permissions.
3. Retrieve the necessary project facts, decisions and approved external evidence. Prefer existing file search; use optional retrieval services only where helpful.
4. Send a concise task packet to the selected specialist, with source references and explicit unknowns. Keep unrelated documents out of context.
5. Collect results, evidence and remaining risks. Store approved decisions in the project and verify the work; escalate missing required context as BLOCKED.

Example packet:

```text
Task: improve mobile navigation without changing the site's identity.
Role: ux_ui_designer
Read: approved brand, site map, motion specification, relevant skill.
Scope: review navigation only; no code edits or deployment.
Evidence: current mobile screenshot and route contract.
Return: prioritized findings, source references, proposed tests, unknowns.
```

## Adapt to your engine

| Mode | Context approach |
| --- | --- |
| Local AI | Small task packets, one worker initially, bounded retrieval, test actual context limits |
| Subscription | Select relevant sources; respect host usage limits and permissions |
| API | Budget input/output and retrieval calls; monitor real provider usage |
| Direct chat | Identify accessible files and tools first; report missing execution and independent review |

Use the existing [context-efficiency skill](../../.agents/skills/context-efficiency/SKILL.md). Compare comparable tasks with and without retrieval; record token usage where available, latency, correctness, evidence quality and rework. The goal is better outcomes, not just shorter prompts. No automatic context router or token meter is included.
