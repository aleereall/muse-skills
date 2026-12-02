# 9Router + Gemini API Setup

## Install 9Router

```bash
npm install -g 9router
9router --host 0.0.0.0 --port 20128  # bind to all interfaces for remote access
```

## Get Gemini API Key

1. Go to https://aistudio.google.com/apikey
2. Login with Google account
3. Click "Create API Key"
4. Copy key (format: `AIzaSy...` or `AQ.Ab8...`)

## Inject Gemini into 9Router (SQLite)

```bash
sqlite3 ~/.9router/db/data.sqlite "INSERT INTO providerConnections (id, provider, authType, name, email, priority, isActive, data, createdAt, updatedAt) VALUES ('gem-001', 'gemini', 'apikey', 'Gemini Pro', '', 1, 1, '{\"apiKey\":\"YOUR_GEMINI_KEY\"}', datetime('now'), datetime('now'));"
```

## Create 9Router API Key (required for auth)

```bash
MACHINE_ID=$(cat ~/.9router/machine-id)
sqlite3 ~/.9router/db/data.sqlite "INSERT INTO apiKeys (id, key, name, machineId, isActive, createdAt) VALUES ('key-001', 'sk-9router-local', 'Local Access', '${MACHINE_ID}', 1, datetime('now'));"
```

## Restart 9Router to pick up DB changes

Kill existing process, restart with `--host 0.0.0.0 --port 20128`.

## Test

```bash
curl -s http://localhost:20128/v1/chat/completions \
  -H "Authorization: Bearer sk-9router-local" \
  -H "Content-Type: application/json" \
  -d '{"model":"gemini/gemini-3.6-flash","messages":[{"role":"user","content":"halo"}],"max_tokens":50}'
```

## Available Gemini Models (2026)

- `gemini/gemini-3.6-flash` — latest flash, fast
- `gemini/gemini-3.5-flash` — stable flash
- `gemini/gemini-3.1-pro-preview` — pro preview
- `gemini/gemini-2.5-pro` — stable pro

**Deprecated**: `gemini-2.5-flash` returns 404 "no longer available to new users".

## Pitfalls

- 9Router dashboard is at `http://VPS_IP:20128/dashboard` — requires `--host 0.0.0.0`
- After restart, model count may drop temporarily (6 instead of 600+) — wait for init
- For custom providers like Pecutai, 9Router may not forward baseUrl correctly — use
  Hermes `custom_providers` config instead
- 9Router auth requires its OWN API key in `apiKeys` table, separate from provider keys

## Hermes Config Integration

Add 9Router as a custom provider in `/root/.hermes/config.yaml`:

```python
import yaml
with open('/root/.hermes/config.yaml','r') as f:
    cfg = yaml.safe_load(f)
new_provider = {
    'name': '9Router',
    'base_url': 'http://localhost:20128/v1',
    'key_env': 'HERMES_9ROUTER_KEY',
    'model': 'gemini/gemini-3.6-flash',
    'api_mode': 'chat_completions',
    'models': ['gemini/gemini-3.6-flash', 'gemini/gemini-3.5-flash']
}
cfg['custom_providers'].insert(0, new_provider)
with open('/root/.hermes/config.yaml','w') as f:
    yaml.dump(cfg, f, default_flow_style=False, allow_unicode=True, sort_keys=False)
```

Then: `export HERMES_9ROUTER_KEY="sk-9router-local"`
