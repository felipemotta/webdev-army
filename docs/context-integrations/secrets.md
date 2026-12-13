# Secrets and security

[Context & integrations](README.md)

## What and why

A secret is a credential that grants access to a service: an API key, access token, database password or private key. The Army should be able to use an approved service without receiving the raw credential in its model context.

Use no secret at all for local inference when it is not required. Prefer the provider's secure sign-in flow for subscriptions. Use narrowly scoped API credentials for approved pay-per-use integrations.

## Choose the right place to store credentials

| Environment | Recommended approach |
| --- | --- |
| Native | Official provider login, OS credential store or a user-controlled secret injector |
| Docker / Dev Container | Inject only required credentials into the intended service at runtime; never bake them into images or build arguments |
| Codespaces | Repository-scoped [Codespaces secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces) or approved provider sign-in |
| Enterprise | Existing managed vault, workload identity or short-lived credential broker, with centrally enforced access |
| Direct AI chat | Authorized connector or host-managed credential flow; never paste keys into the conversation |

## Setup checklist

1. Identify the operation, data classification, environment and owner. Choose a dedicated read-only credential if the tool only reads data.
2. Create the credential using the service's official interface. Store it outside the repository. Prefer short-lived, revocable identities.
3. Configure the chosen tool to obtain the credential through its supported auth mechanism. Do not send it through a prompt, source file, CLI argument or log.
4. Test an authorized read operation and confirm an unauthorized write is denied. Check the tool's logs for accidental disclosure without printing the secret.
5. Revoke unused access and rotate compromised or expired keys. For suspected exposure, revoke immediately and review access logs; deleting a Git file is not sufficient.

Example inventory (names only; not a secret store):

```json
{
  "service": "approved-design-service",
  "environment": "development",
  "secret_ref": "DESIGN_SERVICE_TOKEN",
  "scope": "read-only project designs",
  "owner": "project maintainer",
  "status": "not configured"
}
```

## Security boundaries

```mermaid
flowchart LR
  A[Agent request] --> P[Runtime authorization]
  P --> T[Approved tool or broker]
  S[Secret provider] --> T
  T --> R[Redacted operation result]
  R --> A
```

This diagram is the target trust boundary, not a built-in v2.2.0 broker. Environment variables and ignored files alone do not protect secrets from an agent with shell access. A separate tool process/service with restricted credentials, filesystem and network access is preferable. Scope the workspace, review dependencies and avoid mounting host credential directories or the Docker socket. For enterprise use, configure host-enforced controls and verify isolation.

Never commit secret values, index them in knowledge stores, or place them in prompts, screenshots or test fixtures. Use repository secret scanning where available and verify staged changes before committing. The skeleton ignores common local secret files; an ignore rule is not a security boundary and does not untrack existing files.

See the [security guide](../08-security-networking.md) and [MCP guide](mcp.md). No secret scanner or vault is installed by the Army.
