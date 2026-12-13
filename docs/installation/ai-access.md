# AI access: subscriptions or API usage

The model provider and the workspace are separate. Choose one billing mode deliberately. The Army never provisions paid accounts, installs credentials or changes billing mode for you.

| Engine | Install and sign in |
| --- | --- |
| Codex | [Official Codex documentation](https://developers.openai.com/codex/). Install the CLI or extension, use eligible ChatGPT account usage or configure approved API access. |
| Claude Code | [Official Claude Code setup](https://code.claude.com/docs/en/overview). Install the CLI or extension and sign in with eligible Claude subscription or approved API/provider credentials. |
| OpenCode V2 | [Official setup](https://opencode.ai/docs/) and [providers](https://opencode.ai/docs/providers/). Configure an available provider, choose the `army` primary agent and explicitly select the model. |

From the website root, `python scripts/army.py setup codex` prints the install command, `python scripts/army.py doctor` checks local tools, and `python scripts/army.py start codex` launches the installed engine. Replace the engine ID for other options. For repeatability review and pin the CLI version; OpenCode adapters target the V2 permission schema, not V1.

For external tools and knowledge access, follow [secrets and security](../context-integrations/secrets.md) and [MCP](../context-integrations/mcp.md).

## Subscription

Use the official account login. Included usage and eligibility depend on the provider and plan. Avoid accidentally selecting API-based billing through an existing key: check which authentication mode the engine reports. Cloud compute is separate.

## API usage

Create an approved API credential in your provider account or enterprise gateway. Configure it via the provider's official secure flow or environment/secret manager. Set available provider budgets/limits and monitor actual usage. Do not paste secrets into prompts, commit them, or put them in Docker images. Never assume an API key is included in a consumer subscription.

Start with one model; optional role-specific model routing can be configured in the host after verifying capability and costs. This release does not implement a universal billing meter or automatic model router. See [local AI](local-ai.md) for a no-per-token-fee alternative.
