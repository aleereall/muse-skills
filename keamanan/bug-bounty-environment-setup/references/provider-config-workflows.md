# Provider Configuration Workflows for Bug Bounty Agents

## Integrating Custom LLM Providers (OpenAI-Compatible)

When standard providers (OpenRouter, OpenAI) are rate-limited or unavailable, you can configure alternate endpoints. This is common in restricted environments or when using community proxies.

### General Pattern

1. **Discover available models** via `/v1/models` endpoint:
```bash
curl -s https://<provider>/v1/models \
  -H "Authorization: Bearer <key>"
```

2. **Test a chat completion** before configuring:
```bash
curl -s https://<provider>/v1/chat/completions \
  -H "Authorization: Bearer <key>" \
  -H "Content-Type: application/json" \
  -d '{"model":"<model-id>","messages":[{"role":"user","content":"Hello"}]}'
```

3. **Configure in Hermes** via CLI:
```bash
# Set the model name (this is the model ID the provider expects)
hermes config set model.default "<model-id>"

# Set the provider name (must match a provider in custom_providers list in config.yaml)
hermes config set model.provider "<Provider-Name>"

# If using a custom OpenAI-compatible endpoint, also set base_url
hermes config set model.base_url "https://<provider>/v1"
```

4. **Set the API key** as an environment variable:
```bash
export <PROVIDER_KEY_ENV_VAR>="<key>"
```
   The env var name must match the `key_env` field in the provider's `custom_providers` entry in `~/.hermes/config.yaml`.

### Example: Pecutai.iwwwit.my.id (Community Proxy)

```bash
# 1. Discover models
curl -s https://pecutai.iwwwit.my.id/v1/models \
  -H "Authorization: Bearer <key>"

# 2. Test
curl -s https://pecutai.iwwwit.my.id/v1/chat/completions \
  -H "Authorization: Bearer <key>" \
  -H "Content-Type: application/json" \
  -d '{"model":"claude-sonnet-5","messages":[{"role":"user","content":"Hello"}]}'

# 3. Configure
hermes config set model.default "claude-sonnet-5"
hermes config set model.provider "Pecutai.iwwwit.my.id"
hermes config set model.base_url "https://pecutai.iwwwit.my.id/v1"

# 4. Set env var (must match key_env in custom_providers config)
export HERMES_CUSTOM_PECUTAI_IWWWIT_MY_ID_API_KEY="<key>"
```

### Example: Skidaw.my.id (Multi-Model Proxy)

Supports multiple models via a single API key:
- `z-ai/glm-5.2`
- `blackboxai/moonshotai/kimi-k3`
- `gcli/grok-4.5`
- `meta/muse-spark-1.2-contributor` (requires separate key with 40M token quota)

```bash
hermes config set model.default "z-ai/glm-5.2"
hermes config set model.provider "skidaw.my.id"
hermes config set model.base_url "https://api.skidaw.my.id/v1"
```

### Key Patterns

- Always test endpoint with `curl` before configuring in Hermes
- `hermes config set` modifies `~/.hermes/config.yaml` directly — no need to hand-edit YAML
- Provider name in config must match exactly what's in `custom_providers` list
- Keep API keys in environment variables, never hardcode in config files
- Some providers have separate keys for premium/exclusive models (e.g. Muse Spark)
- **Model switching**: after `hermes config set model.default`, the change takes effect on next message. The `/model` command in Telegram also shows the switch, but config changes persist across sessions.

## Common Issues

- **403 errors**: Key is valid but model not enabled on account. Check `/v1/models` for what's actually available.
- **401 errors**: Key is invalid or missing.
- **"Model not found" / "model_not_allowed"**: Try listing models via `/v1/models` endpoint. The model ID must match exactly (case-sensitive, including path prefixes like `z-ai/glm-5.2`).
- **"Unsupported protocol"**: Check URL scheme; some providers need trailing slash normalization.
- **Env var not persisting**: Environment variables set via `export` in `terminal` don't persist across `execute_code` calls (separate Python subprocess). Use `terminal` with explicit `export` prefix, or set the env var in `~/.bashrc` for persistence.
- **Config edits blocked**: Hermes blocks direct `patch`/`write_file` edits to `~/.hermes/config.yaml` for safety. Always use `hermes config set <key> <value>` CLI commands instead.
