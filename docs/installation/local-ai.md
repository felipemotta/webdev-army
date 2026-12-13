# Local AI: no per-token API fees

Run OpenCode V2 and Ollama on your own machine. Inference is local when you select an installed local model and do not route to a cloud provider. Hardware, electricity, downloads and any remote infrastructure still cost money.

## Same-machine setup (recommended)

1. Install [Ollama](https://ollama.com/) for your OS. Start its service if needed (`ollama serve`). If it is already running, do not start a second server.
2. Pull a model that fits your hardware and supports tool calling. `ollama pull qwen3:8b` is an illustrative lightweight model, not a quality recommendation or guarantee; confirm the model is local rather than a cloud tag.
3. Install OpenCode V2 using the [official instructions](https://opencode.ai/docs/) (current npm package `@opencode/cli`). From the website folder run `python scripts/army.py start opencode`.
4. In OpenCode, choose primary agent `army` and use `/models` to explicitly select your local Ollama model. OpenCode V2 discovers Ollama at `127.0.0.1:11434`. Do not connect a paid provider for a no-fee session. Verify selected model and actual endpoint before sending sensitive context.
5. For an additional provider restriction, merge the `policies` and `providers` entries from [local-only-policy.json](../../web-army/local-only-policy.json) into the project `opencode.json` (preserve the existing `permissions` and `default_agent`). Restart OpenCode and verify only the local Ollama provider is offered, and check the server log for policy warnings. This is an optional project-local OpenCode V2 policy, not a network sandbox; higher-level policy and cloud-tagged Ollama models must also be checked. Remove only the added entries to return to cloud access. Do not assume unrelated tools or services are free.
6. Ask for a read-only specialist smoke test and one small implementation. Start with one worker at a time. Record whether tools, vision, native delegation and tests work; smaller models may need sequential passes.

## Container or remote inference

A container's loopback is not the host loopback. OpenCode V2 supports a remote Ollama endpoint through `providers.ollama.settings.baseURL` in its configuration. Use a deliberately configured private connection (e.g. `http://host.docker.internal:11434/v1` only if the host service is reachable on that interface and access is restricted). Do not bind an unauthenticated Ollama service to public interfaces or expose its port on the internet. Prefer same-machine native execution for no-fee onboarding. A cloud workspace plus a hosted model server can incur infrastructure charges.

## Model quality

Use a model with reliable structured tool calls, enough context and strong coding skills. Visual critique requires a vision-capable model and access to screenshots. Offline research, current legal sources, and native browser tools may be unavailable. The Army records missing evidence as BLOCKED. No guarantee of equivalent creative quality across models.

[OpenCode V2 agents](https://opencode.ai/docs/agents/) · [Provider setup](https://opencode.ai/docs/providers/) · [Models](https://opencode.ai/docs/models/)
