# 9Router — SQLite Direct Injection Method

When the 9Router dashboard is inaccessible (remote VPS, no SSH tunnel), providers and API keys can be injected directly into the SQLite database.

## Prerequisites

```bash
apt-get install -y sqlite3
```

## Database Location

`~/.9router/db/data.sqlite`

## Key Tables

| Table | Purpose |
|-------|---------|
| `providerConnections` | Provider configs (API keys, auth type) |
| `apiKeys` | 9Router's own API keys for Bearer auth |
| `settings` | General settings |
| `combos` | Provider combos |

## Step 1: Inject Provider API Key

```sql
sqlite3 ~/.9router/db/data.sqlite "INSERT INTO providerConnections
  (id, provider, authType, name, email, priority, isActive, data, createdAt, updatedAt)
VALUES
  ('gem-001', 'gemini', 'apikey', 'Gemini Pro', '', 1, 1,
   '{\"apiKey\":\"YOUR_API_KEY_HERE\"}',
   datetime('now'), datetime('now'));"
```

Provider field values: `gemini`, `openai`, `anthropic`, `deepseek`, `openrouter`, `blackbox`, etc.

## Step 2: Create 9Router API Key (for Bearer auth)

```bash
MACHINE_ID=$(cat ~/.9router/machine-id)
sqlite3 ~/.9router/db/data.sqlite "INSERT INTO apiKeys
  (id, key, name, machineId, isActive, createdAt)
VALUES
  ('key-001', 'sk-9router-local', 'Local Access', '${MACHINE_ID}', 1, datetime('now'));"
```

## Step 3: Restart 9Router

9Router caches DB state in memory. Kill and relaunch:

```bash
9router --host 0.0.0.0 --port 20128
```

## Step 4: Test

```bash
curl -s http://localhost:20128/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-9router-local" \
  -d '{"model":"gemini/gemini-3.6-flash","messages":[{"role":"user","content":"Hello"}],"max_tokens":50}'
```

## Gemini API Key (Google AI Studio)

1. Go to https://aistudio.google.com/apikey
2. Login with Google account
3. Click "Create API Key"
4. Copy key (format: `AIzaSy...` or `AQ.Ab8...`)
5. Verify: `curl -s "https://generativelanguage.googleapis.com/v1beta/models?key=YOUR_KEY"`
6. Available models: gemini-2.5-pro, gemini-3-pro-preview, gemini-3.6-flash, gemini-3.5-flash
7. Note: `gemini-2.5-flash` is deprecated (404) — use `gemini-3.6-flash` or newer

## Pitfalls

- **Restart required**: 9Router caches DB in memory. After SQLite changes, kill and restart the process.
- **cli-secret insufficient**: The `~/.9router/auth/cli-secret` file alone does NOT work as Bearer token. You must create an entry in the `apiKeys` table.
- **machine-id binding**: The `apiKeys` row must reference the machine-id from `~/.9router/machine-id` for the key to be recognized.
- **Deprecated Gemini models**: `gemini-2.5-flash` returns 404. Check `/v1beta/models` API for current names before use.
